import sys
from collections import deque

input = sys.stdin.readline

T = int(input())

for _ in range(T):
    p = input().strip()
    n = int(input())
    arr = input().strip()

    # 배열 파싱
    if n > 0:
        arr = deque(map(int, arr[1:-1].split(',')))
    else:
        arr = deque()

    reversed_flag = False
    error_flag = False

    for cmd in p:
        if cmd == 'R':
            reversed_flag = not reversed_flag
        elif cmd == 'D':
            if not arr:
                print("error")
                error_flag = True
                break
            if reversed_flag:
                arr.pop()
            else:
                arr.popleft()

    if not error_flag:
        if reversed_flag:
            arr.reverse()
        print("[" + ",".join(map(str, arr)) + "]")
