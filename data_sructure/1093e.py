import sys

input = sys.stdin.readline


class Node:
    def __init__(self, point, parent):
        self.x, self.y = point

        self.left = None
        self.right = None
        self.parent = parent

        self.min_x = self.max_x = self.x
        self.min_y = self.max_y = self.y

        self.active = 0
        self.count = 0


def build(points, depth, parent):
    if not points:
        return None

    axis = depth % 2

    points.sort(key=lambda point: point[axis])

    mid = len(points) // 2

    node = Node(points[mid], parent)

    nodes[points[mid]] = node

    node.left = build(points[:mid], depth + 1, node)
    node.right = build(points[mid + 1:], depth + 1, node)

    for child in (node.left, node.right):
        if child is not None:
            node.min_x = min(node.min_x, child.min_x)
            node.max_x = max(node.max_x, child.max_x)

            node.min_y = min(node.min_y, child.min_y)
            node.max_y = max(node.max_y, child.max_y)

    return node


def update(x, y, value):
    node = nodes[(x, y)]

    change = value - node.active
    node.active = value

    while node is not None:
        node.count += change
        node = node.parent


def query(node, la, ra, lb, rb):
    if node is None or node.count == 0:
        return 0

    if node.max_x < la or node.min_x > ra:
        return 0

    if node.max_y < lb or node.min_y > rb:
        return 0

    if la <= node.min_x and node.max_x <= ra:
        if lb <= node.min_y and node.max_y <= rb:
            return node.count

    result = 0

    if la <= node.x <= ra and lb <= node.y <= rb:
        result += node.active

    result += query(node.left, la, ra, lb, rb)
    result += query(node.right, la, ra, lb, rb)

    return result


n, m = map(int, input().split())

a = list(map(int, input().split()))
b = list(map(int, input().split()))

position = [0] * (n + 1)

for i in range(n):
    position[a[i]] = i + 1

points = set()

for i in range(n):
    points.add((position[b[i]], i + 1))

queries = []
temp = b.copy()

for i in range(m):
    request = list(map(int, input().split()))
    queries.append(request)

    if request[0] == 2:
        x = request[1] - 1
        y = request[2] - 1

        temp[x], temp[y] = temp[y], temp[x]

        points.add((position[temp[x]], x + 1))
        points.add((position[temp[y]], y + 1))

nodes = {}

root = build(list(points), 0, None)

for i in range(n):
    update(position[b[i]], i + 1, 1)

answers = []

for request in queries:
    if request[0] == 1:
        _, la, ra, lb, rb = request

        result = query(root, la, ra, lb, rb)

        answers.append(str(result))

    else:
        x = request[1] - 1
        y = request[2] - 1

        update(position[b[x]], x + 1, 0)
        update(position[b[y]], y + 1, 0)

        b[x], b[y] = b[y], b[x]

        update(position[b[x]], x + 1, 1)
        update(position[b[y]], y + 1, 1)

print("\n".join(answers))
