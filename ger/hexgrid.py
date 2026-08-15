"""Odd-r offset hex grid (pointy-top rows, odd rows shifted right).

Offset coordinates are what a level designer reads: ``(col, row)``. Adjacency is
computed in axial space and converted back, because the offset neighbour tables
differ by row parity and are the classic place to introduce an asymmetric graph.
``selftest.py`` asserts the adjacency relation is symmetric and that interior
hexes have exactly six neighbours.
"""

AXIAL_DIRS = ((1, 0), (1, -1), (0, -1), (-1, 0), (-1, 1), (0, 1))


def offset_to_axial(col, row):
    return (col - (row - (row & 1)) // 2, row)


def axial_to_offset(q, r):
    return (q + (r - (r & 1)) // 2, r)


def in_bounds(col, row, width, height):
    return 0 <= col < width and 0 <= row < height


def neighbors(col, row, width, height):
    """Every in-bounds neighbour of ``(col, row)``, in a stable order."""
    q, r = offset_to_axial(col, row)
    out = []
    for dq, dr in AXIAL_DIRS:
        nc, nr = axial_to_offset(q + dq, r + dr)
        if in_bounds(nc, nr, width, height):
            out.append((nc, nr))
    return out


def all_hexes(width, height):
    for row in range(height):
        for col in range(width):
            yield (col, row)


def fmt(hex_):
    """The one spelling of a hex used in every message and every artifact."""
    return "(%d,%d)" % hex_
