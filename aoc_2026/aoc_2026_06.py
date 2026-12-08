from collections import defaultdict

from mrm.dijkstra import dijkstra
import mrm.point as pt

def parse():
    with open('data/aoc_2026/06.txt', 'r', encoding='utf8') as f:
        lines = [l.strip('\n') for l in f.readlines()]
    ngh = defaultdict(set)
    for l in lines:
        fm, to_list = l.split('-')
        to = [int(t) for t in to_list.split(',')]
        ngh[int(fm)].update(to)
        for t in to:
            ngh[t].add(int(fm))
    return ngh

def part1(output=False):
    ngh = parse()

    by_size = defaultdict(set)
    for k, v in ngh.items():
        by_size[len(v)].add(k)
    corners = by_size[2]

    if output:
        print('Corners:', corners)

    anchor = corners.pop()
    w = dijkstra(ngh, start_point=anchor, end_point=corners, keep_paths=False)
    corner_dists = [(w[c], c) for c in corners]
    diag = max(corner_dists)
    adj = min(corner_dists)

    from_anchor = [n for n in ngh if w[n] == diag[0] // 2]
    w = dijkstra(ngh, start_point=adj[1], end_point=from_anchor, keep_paths=False)
    from_adj = [n for n in from_anchor if w[n] == diag[0] // 2]

    if output:
        print('Anchor:', anchor)
        print('Corner Dists from Anchor:', [c[0] for c in corner_dists])
        print(f'Dist {diag[0] // 2} from {anchor}: {from_anchor}')
        print(f'And dist {diag[0] // 2} from {adj[1]}: {from_adj}')

    return from_adj[0]

FIXED = [(47, 30), (29, 59), (56, 35)]
def part2(output=False):
    ngh = parse()

    by_size = defaultdict(set)
    for k, v in ngh.items():
        by_size[len(v)].add(k)
    corners = by_size[2]

    if output:
        print('Corners:', corners)

    anchor = corners.pop()
    w, p = dijkstra(ngh, start_point=anchor, end_point=corners, keep_paths=True)
    corner_dists = [(w[c], c) for c in corners]
    diag = max(corner_dists)
    ortho = [c[1] for c in corner_dists if c[0] != diag[0]]

    remain = set(ngh)
    coords = {}
    for y, o in enumerate(p[ortho[0]]):
        coords[o] = (0, y)
    remain.difference_update(p[ortho[0]])
    for x, o in enumerate(p[ortho[1]]):
        coords[o] = (x, 0)
    remain.difference_update(p[ortho[1]])

    if output:
        print('+Y chain:', p[ortho[0]])
        print('+X chain:', p[ortho[1]])

    while any(n in remain for n in [1, 2, 3, 2026]):
        remove = set()
        for r in remain:
            adj = [coords[n] for n in ngh[r] if n in coords]
            if len(adj) == 2:
                right_from_0 = pt.point_add((1, 0), adj[0])
                down_from_1 = pt.point_add((0, 1), adj[1])
                if right_from_0 == down_from_1:
                    coords[r] = right_from_0
                else:
                    coords[r] = pt.point_add((0, 1), adj[0])
                remove.add(r)
        remain -= remove
        if output:
            print(f'Nodes remaining unplaced: {len(remain)}')

    if output:
        print('Got required nodes!\n\nTarget KPs:', FIXED)

    coords_used = [coords[1], coords[2], coords[3], coords[2026]]
    for rot in range(4):
        for y_flip in range(2):
            for x_flip in range(2):
                offset = pt.point_sub(FIXED[0], coords_used[0])
                translated = [pt.point_add(offset, c) for c in coords_used]
                if output:
                    print(f'---\nX Flip: {bool(x_flip)}, Y Flip: {bool(y_flip)}, Rotate: {rot}')
                    print('Coords:', coords_used)
                    print('Offset:', offset)
                    print('Translated:', translated)
                if translated[:-1] == FIXED:
                    return ','.join(str(t) for t in translated[-1])
                coords_used = [(-c[0], c[1]) for c in coords_used]
            coords_used = [(c[0], -c[1]) for c in coords_used]
        coords_used = [(-c[1], c[0]) for c in coords_used]

    return None

if __name__ == '__main__':
    print('Part 1:', part1(True))
    print('Part 2:', part2(True))
