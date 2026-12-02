from collections import Counter
from itertools import pairwise

def parse():
    with open('data/aoc_2026/02.txt', 'r', encoding='utf8') as f:
        lines = [l.strip('\n') for l in f.readlines()]
    return lines[0]

PAT = 'roygbv'
DIST = {}
for i, p1 in enumerate(PAT):
    for j, p2 in enumerate(PAT):
        DIST[(p1, p2)] = j - i
        if j <= i:
            DIST[(p1, p2)] += len(PAT)

def part1(output=False):
    prog = parse()

    tot = sum(DIST[pair] for pair in pairwise('r' + prog))

    return tot

def part2(output=False):
    prog = parse()

    prog_cnt = Counter(prog)
    prog_cnt['r'] += 1
    opt_pat = [PAT[0]] + list(reversed(PAT[1:]))

    tot  = sum(DIST[pair] for pair in pairwise(opt_pat))
    tot += sum(DIST[(p, p)] * (prog_cnt[p] - 1) for p in opt_pat)

    return tot

if __name__ == '__main__':
    print('Part 1:', part1(True))
    print('Part 2:', part2(True))
