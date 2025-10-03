import sys
sys.setrecursionlimit(10**6)  # 재귀 깊이를 기본 1000에서 10^6으로 늘림 → 노드 수가 많아도 DFS 가능

# DFS를 이용해 부모 노드를 찾는 함수
# node: 현재 방문 노드
def find(node):
    check[node] = True  # 현재 노드 방문 처리
    for child in tree[node]:  # 현재 노드와 연결된 자식 노드 탐색
        if not check[child]:      # 방문하지 않은 노드라면
            parents[child] = node  # child의 부모는 현재 node
            find(child)            # child 노드 DFS 재귀 호출

# 입력: n = 트리의 노드 개수
# 예시 입력: "7" → n=7
n = int(sys.stdin.readline().split()[0])

# 트리 표현: 인접 리스트, 1번부터 n번까지 노드 존재
tree = [[] for _ in range(n + 1)]

# 각 노드의 부모 노드를 저장할 리스트
parents = [0] * (n + 1)

# 방문 여부 체크 리스트
check = [False] * (n + 1)

# 간선 입력: n-1개의 줄, 각 줄에 node1, node2
# 예시 입력:
# 1 6
# 6 3
# 3 5
# 4 1
# 2 4
# 4 7
for _ in range(n - 1):
    node1, node2 = map(int, sys.stdin.readline().split())
    tree[node1].append(node2)  # 양방향 연결
    tree[node2].append(node1)

# 루트 노드 1번에서 DFS 시작
find(1)

# 2번 노드부터 n번 노드까지 부모 출력
# sys.stdout.write를 사용하여 빠른 출력
# 예시 출력: 각 노드의 부모가 한 줄씩 출력
sys.stdout.write(''.join([str(parents[i]) + '\n' for i in range(2, n + 1)]))
