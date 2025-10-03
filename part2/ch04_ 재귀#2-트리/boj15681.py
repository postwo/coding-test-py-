import sys
sys.setrecursionlimit(10**6)  # 재귀 깊이 증가: 노드 수가 많아도 DFS 가능

# DFS를 이용해 현재 노드의 서브트리 크기 계산
# node: 현재 방문 노드
def get_sum(node):
    if sum[node] != 0:      # 이미 계산된 노드라면 바로 반환 → 메모이제이션
        return sum[node]
    check[node] = True      # 현재 노드 방문 처리
    result = 1              # 자기 자신 포함
    for child in tree[node]:  # 연결된 자식 노드 탐색
        if not check[child]:   # 방문하지 않았다면
            result += get_sum(child)  # 자식 노드의 서브트리 크기 더하기
    sum[node] = result      # 계산 결과 저장
    return result           # 반환

# 트리 초기화 함수
# n: 노드 수
# parents: 부모 노드 배열, check: 방문 체크 배열
# sum: 서브트리 크기 저장, tree: 인접 리스트
def init(n):
    parents = [0] * (n + 1)
    check = [False] * (n + 1)
    sum = [0] * (n + 1)
    tree = [[] for _ in range(n + 1)]
    return parents, check, sum, tree

# 입력: n=노드 수, r=루트 노드, q=질의 수
# 예시 입력: "5 1 3" → n=5, r=1, q=3
n, r, q = map(int, sys.stdin.readline().split())

# 트리 초기화
parents, check, sum, tree = init(n)

# 간선 입력: n-1개
# 예시 입력:
# 1 2
# 1 3
# 2 4
# 3 5
for _ in range(n - 1):
    u, v = map(int, sys.stdin.readline().split())
    tree[u].append(v)  # 양방향 연결
    tree[v].append(u)

# 루트 노드에서 DFS로 모든 서브트리 크기 계산
sum[r] = get_sum(r)

# 질의 처리: 각 질의는 노드 u의 서브트리 크기 반환
# 예시 질의 입력: 1, 2, 3
for _ in range(q):
    u = int(sys.stdin.readline())
    sys.stdout.write(str(sum[u]) + "\n")  # 빠른 출력
