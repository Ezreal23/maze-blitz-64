import os
import sys

# Bit-parallel BFS: each maze is one big-int bitmask (a zero padding
# column on both sides stops left/right shifts wrapping rows), and a
# whole BFS level expands with four shifts and two ANDs, so the cost
# is distance x mask-words instead of per-cell Python work.
TABLE = bytes.maketrans(b'.#SE', b'1011')


def solve(data):
    tokens = data.split()
    if not tokens:
        return ''
    t = int(tokens[0])
    pos = 1
    answers = []
    for _ in range(t):
        rows = int(tokens[pos]); cols = int(tokens[pos + 1]); pos += 2
        width = cols + 2
        open_mask = 0
        start = goal = 0
        for y in range(rows):
            row = tokens[pos]; pos += 1
            bits = int(row.translate(TABLE), 2)
            open_mask |= bits << ((rows - 1 - y) * width + 1)
            s = row.find(b'S')
            if s >= 0:
                start = 1 << ((rows - 1 - y) * width + cols - s)
            e = row.find(b'E')
            if e >= 0:
                goal = 1 << ((rows - 1 - y) * width + cols - e)
        if start == goal:
            answers.append('0')
            continue
        visited = start
        frontier = start
        dist = 0
        answer = -1
        while frontier:
            dist += 1
            frontier = ((frontier << 1) | (frontier >> 1)
                        | (frontier << width) | (frontier >> width)) & open_mask & ~visited
            if frontier & goal:
                answer = dist
                break
            visited |= frontier
        answers.append(str(answer))
    assert len(answers) == t
    return '\n'.join(answers) + '\n'


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    for name in sorted(os.listdir(in_dir)):
        if not name.endswith('.in'):
            continue
        with open(os.path.join(in_dir, name), 'rb') as fh:
            data = fh.read()
        result = solve(data)
        with open(os.path.join(out_dir, name[:-3] + '.out'), 'w') as fh:
            fh.write(result)


if __name__ == '__main__':
    main()
