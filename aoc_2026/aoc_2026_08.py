from math import sqrt, ceil

import mrm.ansi_term as ansi

def parse():
    with open('data/aoc_2026/08.txt', 'r', encoding='utf8') as f:
        lines = [l.strip('\n') for l in f.readlines()]
    seed = lines[0].split(': ')[1]
    start = int(lines[1].split(': ')[1])
    length = int(lines[2].split(': ')[1])
    return seed, start, length

def part1(output=False):
    seed, start, length = parse()

    if output:
        print(f'Seed: {seed}')

    i = 0
    while len(seed) < start - 1 + length - 1:
        seed = seed + ''.join(reversed(seed[i - 1 : i - 1 + i]))
        if output:
            print(f'Round {i:2} Len {len(seed):4}')
        i += 1

    return seed[start - 1 : start - 1 + length]

def part2(output=False):
    seed, start, length = parse()
    start += 100000000000000

    i = ceil((sqrt(1 + 8 * (start - 1 + length)) - 1) / 2)
    ls = (i * (i + 1)) // 2 + len(seed)
    track = list(range(start-1, start-1+length))

    while any(t >= len(seed) for t in track):
        # Each round copies indexes (i - 1 + i - 1 .. i - 1) to (ls - i .. ls - 1)
        # Calling these             (src_s         .. src_e) to (dst_s  .. dst_e )

        i = ceil((sqrt(1 + 8 * (max(track) + 1)) - 1) / 2)
        ls = (i * (i + 1)) // 2 + len(seed)

        dst_s = ls - i
        while max(track) < dst_s:
            ls -= i
            i -= 1
            dst_s = ls - i

        src_s = i - 1 + i - 1
        dst_e = ls - 1
        track = [src_s - (t - dst_s) if t in range(dst_s, dst_e + 1) else t for t in track]
        if output:
            print(f'Round {i} Len {ls}')
            print(', '.join(ansi.green(str(t)) if t < len(seed) else str(t) for t in track))
            print(''.join(seed[t] if t < len(seed) else '_' for t in track))
            print()

    return ''.join(seed[t] for t in track)

if __name__ == '__main__':
    print('Part 1:', part1(True))
    print('Part 2:', part2(True))
