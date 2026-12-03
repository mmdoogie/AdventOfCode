import mrm.point as pt

def parse():
    with open('data/aoc_2026/03.txt', 'r', encoding='utf8') as f:
        lines = [l.strip('\n') for l in f.readlines()]
    return len(lines), pt.grid_as_dict(lines, lambda x: x == '#')

def part1(output=False):
    grid_sz, trees = parse()

    sq_cnt = 0
    for x, y in trees:
        for sq_sz in range(1, grid_sz - max(x, y)):
            if (x + sq_sz, y) in trees and (x, y + sq_sz) in trees and (x + sq_sz, y + sq_sz) in trees:
                sq_cnt += 1
                if output:
                    print(f'{sq_sz + 1}x{sq_sz + 1} @ ({x}, {y})')
    return sq_cnt

def part2(output=False):
    grid_sz, trees = parse()

    sq_cnt = 0
    for x, y in trees:
        for sq_sz in range(1, grid_sz - y):
            for rot in range(sq_sz):
                if (x + sq_sz - rot, y + rot) in trees and (x - rot, y + sq_sz - rot) in trees and (x + sq_sz - 2 * rot, y + sq_sz) in trees:
                    sq_cnt += 1
                    if output:
                        print(f'{sq_sz + 1}x{sq_sz + 1} @ ({x - rot}, {y}) R={rot}')
    return sq_cnt

if __name__ == '__main__':
    print('Part 1:', part1(True))
    print('Part 2:', part2(True))
