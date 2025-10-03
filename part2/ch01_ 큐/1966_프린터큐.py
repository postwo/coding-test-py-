import sys
from collections import deque

input = sys.stdin.readline

t = int(input())  # 테스트케이스 수

for _ in range(t):
    n, m = map(int, input().split())
    priorities = list(map(int, input().split()))

    queue = deque((i, p) for i, p in enumerate(priorities))
    order = 0

    while queue:
        idx, priority = queue.popleft()
        # 남은 문서 중 더 높은 중요도가 있는지 확인
        if any(priority < q[1] for q in queue):
            queue.append((idx, priority))  # 뒤로 보냄
        else:
            order += 1  # 실제 출력
            if idx == m:  # 찾던 문서라면
                print(order)
                break
