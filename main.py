import glob, os, sys
from collections import deque

def main():
    files = glob.glob('/input/*.in')
    if files:
        with open(files[0], 'rb') as f:
            raw = f.read()
        in_name = os.path.basename(files[0])
        out_name = os.path.splitext(in_name)[0] + '.out'
        out_path = os.path.join('/output', out_name)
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
            # copy
            for c in range(C):
                ch = row[c]
                idx = base + c
                if ch != 35:  # not wall
                    grid[idx] = 46
                    if ch == 83:
                        s = idx
                    elif ch == 69:
                        e = idx
        dist = [-1] * N
        dist[s] = 0
        dq = deque((s,))
        found = False
        while dq and not found:
            v = dq.popleft()
            nd = dist[v] + 1
            # up
            nv = v - W
            if grid[nv] != 35 and dist[nv] == -1:
                if nv == e:
                    found = True
                else:
                    dist[nv] = nd; dq.append(nv)
            if not found:
                nv = v + W
                if grid[nv] != 35 and dist[nv] == -1:
                    if nv == e:
                        found = True
                    else:
                        dist[nv] = nd; dq.append(nv)
            if not found:
                nv = v - 1
                if grid[nv] != 35 and dist[nv] == -1:
                    if nv == e:
                        found = True
                    else:
                        dist[nv] = nd; dq.append(nv)
            if not found:
                nv = v + 1
                if grid[nv] != 35 and dist[nv] == -1:
                    if nv == e:
                        found = True
                    else:
                        dist[nv] = nd; dq.append(nv)
        if found:
            # distance to e = dist of v +1, but we didn't set; compute
            # v is current popped; e neighbor distance nd
            res.append(str(nd))
        else:
            # e may have been set? check dist[e]
            if dist[e] != -1:
                res.append(str(dist[e]))
            else:
                res.append('-1')

    out = '\n'.join(res) + '\n'
    if out_path is not None:
        os.makedirs('/output', exist_ok=True)
        with open(out_path, 'w') as f:
            f.write(out)
    else:
        sys.stdout.write(out)

if __name__ == '__main__':
    main()
