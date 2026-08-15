"""Generate -> Evaluate -> Refine, with a circuit breaker at 3 refine passes.

    python -m ger.pipeline --seed 7
    python -m ger.pipeline --batch 12
    python -m ger.pipeline --selftest
"""

import argparse
import json
import os
import sys

from . import evaluator, generator, refiner, rules
from .hexgrid import fmt

MAX_REFINE_PASSES = 4

OUT_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")


class RunResult(object):
    def __init__(self, seed):
        self.seed = seed
        self.seed_layout = None
        self.layout = None
        self.passes = []              # [(pass_no, report, action, finding)]
        self.final_report = None
        self.status = None            # ACCEPTED | ESCALATED
        self.escalation = None

    @property
    def refine_count(self):
        return sum(1 for p in self.passes if p[2] is not None)


def run(seed, rs, quiet=False):
    result = RunResult(seed)
    layout = generator.generate(seed, rs)
    result.seed_layout = layout.render(rs)
    result.layout = layout

    for pass_no in range(MAX_REFINE_PASSES + 1):
        report = evaluator.evaluate(layout, rs)
        if report.passed:
            result.final_report = report
            result.status = "ACCEPTED"
            result.passes.append((pass_no, report, None, None))
            return result

        if pass_no == MAX_REFINE_PASSES:
            result.final_report = report
            result.status = "ESCALATED"
            result.escalation = _escalate(seed, report, MAX_REFINE_PASSES)
            result.passes.append((pass_no, report, None, None))
            return result

        action, finding = refiner.refine(layout, rs, report)
        result.passes.append((pass_no, report, action, finding))
        if action is None:
            result.final_report = report
            result.status = "ESCALATED"
            result.escalation = _escalate(
                seed, report, pass_no,
                unfixable="the refiner has no legal repair for %s at %s on this "
                          "map" % (finding.rule, fmt(finding.hex)))
            return result

    raise AssertionError("unreachable")


def _escalate(seed, report, passes_used, unfixable=None):
    lines = [
        "ESCALATION — seed %d: layout not certified after %d refine pass(es) "
        "(circuit breaker limit %d)." % (seed, passes_used, MAX_REFINE_PASSES),
        "Unresolved:",
    ]
    for f in sorted(report.findings, key=lambda f: (f.layer, f.rule, f.hex)):
        lines.append("  - rule %s at hex %s — %s" % (f.rule, fmt(f.hex), f.detail))
    if unfixable:
        lines.append("Cause: %s." % unfixable)
    else:
        lines.append("Cause: repairs did not converge within the pass budget.")
    lines.append("Action required: a designer must resolve the hexes above, or "
                 "the seed must be discarded. The pipeline emits nothing.")
    return "\n".join(lines)


def write_artifacts(result, rs):
    if not os.path.isdir(OUT_DIR):
        os.makedirs(OUT_DIR)
    stem = "seed%03d" % result.seed
    md_path = os.path.join(OUT_DIR, stem + ".md")
    with open(md_path, "w", encoding="utf-8") as fh:
        fh.write(render_report(result, rs))

    json_path = None
    if result.status == "ACCEPTED":
        json_path = os.path.join(OUT_DIR, stem + ".layout.json")
        with open(json_path, "w", encoding="utf-8") as fh:
            fh.write(result.layout.to_json(rs))
    return md_path, json_path


def render_report(result, rs):
    out = ["# Scenario layout — seed %d" % result.seed, ""]
    out.append("Rules source: `%s`" % os.path.relpath(rs.source, os.path.dirname(OUT_DIR)))
    out.append("")
    out.append("## As generated")
    out.append("```")
    out.append(result.seed_layout)
    out.append("```")
    out.append("")
    out.append("## Evaluate / refine trace")
    for pass_no, report, action, finding in result.passes:
        out.append("")
        out.append("### Pass %d — %s" % (pass_no, "PASS" if report.passed else "FAIL"))
        if report.passed:
            out.append("All six rules satisfied.")
            continue
        for f in sorted(report.findings, key=lambda f: (f.layer, f.rule, f.hex)):
            out.append("- **%s** (layer %d) at `%s` — %s"
                       % (f.rule, f.layer, fmt(f.hex), f.detail))
        if action is not None:
            out.append("")
            out.append("Refiner: `%s`" % action)
        elif finding is not None:
            out.append("")
            out.append("Refiner: no legal repair for %s." % finding.rule)
    out.append("")
    out.append("## Outcome — %s" % result.status)
    if result.status == "ACCEPTED":
        out.append("")
        out.append("```")
        out.append(result.layout.render(rs))
        out.append("```")
        out.append("")
        out.append("Refine passes used: %d of %d."
                   % (result.refine_count, MAX_REFINE_PASSES))
    else:
        out.append("")
        out.append("```")
        out.append(result.escalation)
        out.append("```")
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(prog="ger.pipeline")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--batch", type=int, default=0,
                    help="run seeds 1..N and print a summary table")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--no-write", action="store_true")
    args = ap.parse_args(argv)

    if args.selftest:
        from . import selftest
        return selftest.main()

    rs = rules.load()

    if args.batch:
        rows = []
        for seed in range(1, args.batch + 1):
            r = run(seed, rs)
            if not args.no_write:
                write_artifacts(r, rs)
            first = r.passes[0][1]
            rows.append((seed, r.status, r.refine_count,
                         ",".join(sorted({f.rule for f in first.findings})) or "-"))
        print("seed  status      refines  caught-on-first-eval")
        for seed, status, n, caught in rows:
            print("%4d  %-10s  %7d  %s" % (seed, status, n, caught))
        accepted = sum(1 for r in rows if r[1] == "ACCEPTED")
        print("\n%d/%d accepted, %d escalated"
              % (accepted, len(rows), len(rows) - accepted))
        return 0

    result = run(args.seed, rs)
    print(render_report(result, rs))
    if not args.no_write:
        md, js = write_artifacts(result, rs)
        print("wrote %s" % md)
        if js:
            print("wrote %s" % js)
    return 0 if result.status == "ACCEPTED" else 2


if __name__ == "__main__":
    sys.exit(main())
