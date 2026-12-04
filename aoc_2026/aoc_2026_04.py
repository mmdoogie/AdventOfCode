from mrm.iter import batched

def parse():
    with open('data/aoc_2026/04.txt', 'r', encoding='utf8') as f:
        lines = [l.strip('\n') for l in f.readlines()]
    return lines

def cost(l):
    for pfx_sz in range(1, len(l)):
        pfx = l[:pfx_sz]
        for cmp in batched(l[pfx_sz:], pfx_sz):
            for i, (c, p) in enumerate(zip(cmp, pfx)):
                if c in (p, '?'):
                    continue
                if p == '?':
                    pfx = pfx[:i] + c + pfx[i + 1:]
                    continue
                break
            else:
                continue
            break
        else:
            return pfx_sz, pfx
    return len(l), l

def part1(output=False):
    lines = parse()
    tot = 0
    for l in lines:
        if all(c == '?' for c in l):
            tot += 1
            continue
        c, pfx = cost(l)
        if output:
            print(f'{l:8} COST {c} {pfx:7}')
        tot += c
    return tot

def part2(output=False):
    lines = parse()
    c, pfx = cost(''.join(lines))
    if output:
        print('Command:', pfx)
    return c

if __name__ == '__main__':
    print('Part 1:', part1(True))
    print('Part 2:', part2(True))
