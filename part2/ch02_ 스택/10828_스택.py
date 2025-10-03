import sys

n = int(sys.stdin.readline())   # 명령의 수 입력
stack = []                      # 스택 초기화

for _ in range(n):
    cmd = sys.stdin.readline().strip().split()

    # push X
    if cmd[0] == "push":
        stack.append(int(cmd[1]))

    # pop
    elif cmd[0] == "pop":
        if stack:
            print(stack.pop())
        else:
            print(-1)

    # size
    elif cmd[0] == "size":
        print(len(stack))

    # empty
    elif cmd[0] == "empty":
        print(0 if stack else 1)

    # top
    elif cmd[0] == "top":
        if stack:
            print(stack[-1])
        else:
            print(-1)
