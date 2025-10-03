import sys
from collections import deque

input = sys.stdin.readline

N = int(input())  # 버퍼 크기
buffer = deque()

while True:
    x = int(input())
    if x == -1:  # 입력 종료
        break
    elif x == 0:  # 패킷 처리
        if buffer:
            buffer.popleft()
    else:  # 패킷 도착
        if len(buffer) < N:
            buffer.append(x)

if buffer:
    print(*buffer)
else:
    print("empty")
