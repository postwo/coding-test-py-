import sys
from collections import deque

input = sys.stdin.readline

n = int(input())  # 명령의 수
queue = deque()

for _ in range(n):
    command = input().strip().split()

    if command[0] == "push":
        queue.append(command[1])  # 정수를 큐 뒤에 넣기
    elif command[0] == "pop":
        if queue:
            print(queue.popleft())  # 가장 앞 원소 제거 후 출력
        else:
            print(-1)
    elif command[0] == "size":
        print(len(queue))
    elif command[0] == "empty":
        print(0 if queue else 1)
    elif command[0] == "front":
        if queue:
            print(queue[0])  # 맨 앞 원소 출력
        else:
            print(-1)
    elif command[0] == "back":
        if queue:
            print(queue[-1])  # 맨 뒤 원소 출력
        else:
            print(-1)
