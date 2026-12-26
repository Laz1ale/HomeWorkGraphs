def prefix_sum(arr):
    prefix = [0]

    for num in arr:
        prefix.append(prefix[-1] + num)

    return prefix


n = int(input())
v = list(map(int, input().split()))

u = sorted(v)

prefix_v = prefix_sum(v)
prefix_u = prefix_sum(u)

m = int(input())

for i in range(m):
    type_query, l, r = map(int, input().split())

    if type_query == 1:
        print(prefix_v[r] - prefix_v[l - 1])
    else:
        print(prefix_u[r] - prefix_u[l - 1])
