maze = [
    [9, 9, 9, 9, 9, 9, 9, 9, 9],
    [9, 0, 0, 0, 9, 9, 0, 9, 9],
    [9, 0, 9, 9, 0, 0, 0, 0, 9],
    [9, 0, 0, 0, 0, 9, 9, 9, 9],
    [9, 9, 0, 9, 0, 9, 0, 1, 9],
    [9, 0, 0, 9, 0, 0, 0, 9, 9],
    [9, 0, 9, 0, 0, 9, 0, 0, 9],
    [9, 9, 9, 9, 9, 9, 9, 9, 9]
]

# 左、上、右、下
d = [[0, -1], [-1, 0], [0, 1], [1, 0]]
name = ["左", "上", "右", "下"]

def search(log):
    x, y = log[-1]
    indent = "  " * (len(log) - 1)
    print(f"{indent}search 而家喺 [{x},{y}]  log={log}")

    if maze[x][y] == 1:
        print(f"{indent}★ 到終點 return {len(log) - 1}")
        return len(log) - 1

    depth = [999999]
    for i, move in enumerate(d):
        nx, ny = x + move[0], y + move[1]
        if maze[nx][ny] != 9 and [nx, ny] not in log:
            print(f"{indent}試{name[i]} push [{nx},{ny}]")
            log.append([nx, ny])
            depth.append(search(log))
            log.pop(-1)
            print(f"{indent}pop  [{nx},{ny}]  退返去 [{x},{y}]  log={log}")

    if min(depth) == 999999:
        print(f"{indent}✗ [{x},{y}] 死路 return 999999")
    else:
        print(f"{indent}return min{depth} = {min(depth)}")
    return min(depth)

print("答案:", search([[1, 1]]))
