import sys
from collections import deque

input = sys.stdin.readline

n, k = map(int, input().split())
dq = deque(range(1, n + 1))  # 1 ~ N까지 덱에 넣기
result = []

while dq:
    dq.rotate(-(k - 1))   # k-1 만큼 왼쪽으로 회전
    result.append(dq.popleft())  # 맨 앞 사람 제거

print("<" + ", ".join(map(str, result)) + ">")