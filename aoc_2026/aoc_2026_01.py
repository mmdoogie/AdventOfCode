from collections import Counter

import mrm.ansi_term as ansi
from mrm.util import big_pi

def parse():
    with open('data/aoc_2026/01.txt', 'r', encoding='utf8') as f:
        lines = [l.strip('\n') for l in f.readlines()]
    return lines

def part1(output=False):
    lines = parse()

    if not output:
        return big_pi(x[0] for x in Counter(int(l) for l in lines).most_common(3))

    cnt = Counter(int(l) for l in lines)
    order = cnt.most_common()
    top = [x[0] for x in order[:3]]

    print('\nID  Cnt')
    for i, c in order[:3]:
        print(ansi.red(str(i)), c)
    for i, c in order[4:7]:
        print(i, c)
    print('...\n')
    print(' * '.join(ansi.red(str(t)) for t in top), '=', big_pi(top))
    print()

    return big_pi(top)

def part2(output=False):
    lines = parse()

    if not output:
        return big_pi(x[0] for x in Counter(int(l) for l in lines).most_common()[-3:])

    cnt = Counter(int(l) for l in lines)
    order = cnt.most_common()
    bot = [x[0] for x in order[-3:]]

    print('\nID  Cnt')
    print('...')
    for i, c in order[-7:-3]:
        print(i, c)
    for i, c in order[-3:]:
        print(ansi.blue(str(i)), c)
    print()
    print(' * '.join(ansi.blue(str(t)) for t in bot), '=', big_pi(bot))
    print()

    return big_pi(bot)

if __name__ == '__main__':
    print('Part 1:', part1(True))
    print('Part 2:', part2(True))
