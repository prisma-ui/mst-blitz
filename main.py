import os


def solve(data):
    toks = data.split()
    n = int(toks[0])
    if n == 1:
        return 0
    # Bucket edges by the digit length of the weight token. Weights have no
    # leading zeros, so inside one length, byte order is numeric order: the
    # buckets in ascending length, each sorted, are the edges in Kruskal
    # order, and only edges actually scanned need their tokens parsed.
    buckets = [[] for _ in range(20)]
    for w, u, v in zip(toks[4::3], toks[2::3], toks[3::3]):
        buckets[len(w)].append((w, u, v))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for bucket in buckets:
        bucket.sort()
        for w, u, v in bucket:
            ru = int(u)
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = int(v)
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru == rv:
                continue
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += int(w)
            taken += 1
            if taken == need:
                return total
    return -1


name = os.listdir('/input')[0]
with open('/input/' + name, 'rb') as fh:
    answer = solve(fh.read())
with open('/output/' + name[:-2] + 'out', 'w') as fh:
    fh.write(str(answer) + '\n')
