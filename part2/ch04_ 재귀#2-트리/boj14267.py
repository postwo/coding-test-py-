import sys
sys.setrecursionlimit(10**6)  # 재귀 깊이 증가: 직원 수가 많아도 DFS 가능

# DFS를 이용해 상사 포인트를 부하 직원에게 전달
# node: 현재 노드(직원)
def next(node):
    for child in tree[node]:         # 현재 직원의 모든 부하 직원(child) 탐색
        like[child] += like[node]    # 상사의 점수를 부하 직원에게 누적
        next(child)                  # 부하 직원 DFS 재귀 호출

# 입력: n=직원 수, m=질의 수
# 예시 입력: "5 3" → n=5, m=3
n, m = map(int, sys.stdin.readline().split())

# 부모 배열: 각 직원의 상사 번호
parent = [0] * (n + 1)

# 직원별 포인트 누적
like = [0] * (n + 1)

# 트리 구조: 각 직원의 부하 직원 리스트
tree = [[] for _ in range(n + 1)]

# 직원 상사 정보 입력
# 예시 입력: "-1 1 1 2 2" → 1번 루트, 2,3은 1번 부하, 4,5는 2번 부하
p = sys.stdin.readline().split()
for i in range(1, n + 1):
    parent[i] = int(p[i - 1])
    if parent[i] != -1:             # 루트(-1)가 아니라면
        tree[parent[i]].append(i)   # 상사의 부하 직원 리스트에 추가

# 질의 입력: 각 직원에게 점수 추가
# 예시 입력:
# 1 10
# 2 5
# 5 2
for _ in range(m):
    employee, point = map(int, sys.stdin.readline().split())
    like[employee] += point        # 해당 직원에게 점수 추가

# 루트 직원(1번)부터 DFS 시작 → 상사의 점수를 부하 직원에게 전달
next(1)

# 최종 각 직원의 점수 출력 (1번부터 n번까지)
# sys.stdout.write 사용 → 빠른 출력
sys.stdout.write(" ".join(map(str, like[1:])))
