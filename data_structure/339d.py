n, m = map(int, input().split())
a = list(map(int, input().split()))

size = 2 ** n
tree = [0] * (2 * size)

for i in range(size):
    tree[size + i] = a[i]

level = size // 2
use_or = True

while level > 0:
    for i in range(level, level * 2):
        if use_or:
            tree[i] = tree[2 * i] | tree[2 * i + 1]
        else:
            tree[i] = tree[2 * i] ^ tree[2 * i + 1]

    use_or = not use_or
    level //= 2

for i in range(m):
    p, b = map(int, input().split())

    pos = size + p - 1
    tree[pos] = b

    pos //= 2
    use_or = True

    while pos > 0:
        if use_or:
            tree[pos] = tree[2 * pos] | tree[2 * pos + 1]
        else:
            tree[pos] = tree[2 * pos] ^ tree[2 * pos + 1]

        use_or = not use_or
        pos //= 2

    print(tree[1])
