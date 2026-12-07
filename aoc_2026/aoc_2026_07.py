from functools import cache

import z3

def parse(output):
    with open('data/aoc_2026/07.txt', 'r', encoding='utf8') as f:
        lines = [l.strip('\n') for l in f.readlines()]

    locs = {}
    to_proc = set(lines)
    if output:
        print('Processing', len(to_proc), 'lines.')
    while to_proc:
        done = set()
        for l in to_proc:
            match l.split(' '):
                case [node, 'is', 'at', coords]:
                    locs[node] = tuple(int(c) for c in coords.split(','))
                case [node, 'is', off, 'from', oth1]:
                    if oth1 in locs:
                        locs[node] = tuple(o1 + o for o1, o in zip(locs[oth1], (int(o) for o in off.split(','))))
                    elif node in locs:
                        locs[oth1] = tuple(n - o for n, o in zip(locs[node], (int(o) for o in off.split(','))))
                    else:
                        continue
                case [node, 'is', 'between', oth1, 'and', oth2]:
                    if oth1 in locs and oth2 in locs:
                        locs[node] = tuple((o1 + o2) // 2 for o1, o2 in zip(locs[oth1], locs[oth2]))
                    elif node in locs and oth1 in locs:
                        locs[oth2] = tuple(2 * n - o1 for n, o1 in zip(locs[node], locs[oth1]))
                    elif node in locs and oth2 in locs:
                        locs[oth1] = tuple(2 * n - o2 for n, o2 in zip(locs[node], locs[oth2]))
                    else:
                        continue
                case _:
                    continue
            done.add(l)
        to_proc -= done
        if not done:
            break
        if output:
            print(len(to_proc), 'lines remaining.', len(locs), 'nodes placed.')
    return to_proc, locs

def part1(output=False):
    _, locs = parse(output)
    return ','.join(str(x) for x in locs['SHOVEL'])

def part2(output=False):
    to_proc, locs = parse(output)

    @cache
    def vars_for(n):
        return (z3.Real(f'{n}_x'), z3.Real(f'{n}_y'))

    solver = z3.Solver()

    for node, loc in locs.items():
        for n, l in zip(vars_for(node), loc):
            solver.add(n == l)

    for l in to_proc:
        match l.split(' '):
            case [node, 'is', off, 'from', oth1]:
                for n, o, t in zip(vars_for(node), vars_for(oth1), (int(x) for x in off.split(','))):
                    solver.add(n == o + t)
            case [node, 'is', 'between', oth1, 'and', oth2]:
                for n, o, t in zip(vars_for(node), vars_for(oth1), vars_for(oth2)):
                    solver.add(2 * n == o + t)

    assert solver.check() == z3.sat

    return ','.join(str(solver.model()[n]) for n in vars_for('X'))

if __name__ == '__main__':
    print('Part 1:', part1(True))
    print('Part 2:', part2(True))
