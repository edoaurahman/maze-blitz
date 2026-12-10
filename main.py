import glob, os, sys
from collections import deque

def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    files = sorted(glob.glob(os.path.join(in_dir, '*.in')))
    if files:
        with open(files[0], 'rb') as f:
            raw = f.read()
        in_name = os.path.basename(files[0])
        out_name = os.path.splitext(in_name)[0] + '.out'
        out_path = os.path.join(out_dir, out_name)
    else:
        raw = sys.stdin.buffer.read()
        out_path = None

    it = iter(raw.split())
    T = int(next(it))
    res = []
    for _ in range(T):
        R = int(next(it)); C = int(next(it))
        W = C + 2
        H = R + 2
        N = W * H
        grid = bytearray(b'#' * N)
        s = -1; e = -1
        for r in range(R):
            row = next(it)
            base = (r + 1) * W + 1
            for c in range(C):
                ch = row[c]
                idx = base + c
                if ch != 35:
                    grid[idx] = 46
                    if ch == 83:
                        s = idx
                    elif ch == 69:
                        e = idx
        dist = [-1] * N
        dist[s] = 0
        dq = deque((s,))
        found = False
        nd = 0
        while dq and not found:
            v = dq.popleft()
            nd = dist[v] + 1
            for nv in (v - W, v + W, v - 1, v + 1):
                if grid[nv] != 35 and dist[nv] == -1:
                    if nv == e:
                        found = True
                        break
                    dist[nv] = nd
                    dq.append(nv)
        if found:
            res.append(str(nd))
        elif dist[e] != -1:
            res.append(str(dist[e]))
        else:
            res.append('-1')

    out = '\n'.join(res) + '\n'
    if out_path is not None:
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, 'w') as f:
            f.write(out)
    else:
        sys.stdout.write(out)

if __name__ == '__main__':
    main()
