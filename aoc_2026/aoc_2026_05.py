from collections import defaultdict
from functools import partial, reduce
from itertools import product
import re

from numpy import base_repr

def parse():
    with open('data/aoc_2026/05.txt', 'r', encoding='utf8') as f:
        lines = [l.strip('\n') for l in f.readlines()]
    btn_re = re.compile(r'\[.*?\]')
    btns = btn_re.findall(lines[0])
    return btns

def fn_for_btn(b):
    match b:
        case '[bksp]':
            return lambda x: 0 if x < 10 else int(str(x)[:-1])
        case '[oct]':
            return lambda x: int(base_repr(x, 8))

    match list(b)[1:-1]:
        case ['*', v]:
            return lambda x: x * int(v)
        case ['/', v]:
            return lambda x: x // int(v)
        case [fm, '-', '>', to]:
            return lambda x: int(str(x).replace(fm, to))

    return lambda x: x * 10 + int(b[1])

def part1(output=False):
    btns = parse()
    fns = {fn_for_btn(b): b for b in btns}

    hit = set()
    for r in range(1, 4):
        for to_apply in product(fns, repeat=r):
            v = reduce(lambda acc, f: f(acc), to_apply, 0)
            if output and v not in hit:
                print(f'{v:3} is', ' '.join([fns[b] for b in to_apply]))
            hit.add(v)

    return sum(hit)

def part2(output=False):
    btns = parse()

    def apply_with_limit(fn, x):
        v = fn(x)
        return v if v <= 9999 else x

    fns = {partial(apply_with_limit, fn_for_btn(b)): b for b in btns}

    reachable = {0: []}
    ways = defaultdict(int)
    next_gen = {0: []}
    while next_gen:
        next_gen.clear()
        for at, at_path in reachable.items():
            for fn in fns:
                res = fn(at)
                ways[res] += 1
                if res in reachable or res in next_gen:
                    continue
                next_gen[res] = at_path + [fns[fn]]
        reachable.update(next_gen)
        if output:
            print(f'Wave reached {len(next_gen)}')

    if output:
        val, seq = max(reachable.items(), key=lambda x: len(x[1]))
        print('Longest seq:', ' '.join(seq), '==', val)
        print(f'Total reachable numbers: {len(reachable)}')
        print(f'Total valid sequences: {sum(ways.values())}')

    return sum(reachable)

if __name__ == '__main__':
    print('Part 1:', part1(True))
    print('Part 2:', part2(True))
