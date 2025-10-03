import sys

# DFS 기반 외판원 문제 해결 함수
# start: 시작 도시, node: 현재 도시, total_cost: 지금까지 누적 비용, count: 방문한 도시 수
def travel(start, node, total_cost, count):
    global answer
    # 모든 도시를 방문하고 다시 시작점으로 돌아왔으면 최소 비용 갱신
    if count == n and start == node:
        answer = min(answer, total_cost)
        return
    # 다음 방문할 도시 탐색
    for i in range(n):
        # 이동 비용이 존재하고 아직 방문하지 않은 도시라면
        if w[node][i] != 0 and not visited[i]:
            visited[i] = True             # 방문 처리
            travel(start, i, total_cost + w[node][i], count + 1)  # 재귀 호출
            visited[i] = False            # 방문 취소(backtracking)

# 입력: n = 도시 수
# 예시 입력: "4" → 4개의 도시
n = int(sys.stdin.readline())

# 이동 비용 행렬 w[n][n]
# 예시 입력:
# 0 10 15 20
# 10 0 35 25
# 15 35 0 30
# 20 25 30 0
w = []
for _ in range(n):
    w.append(list(map(int, sys.stdin.readline().split())))

# 방문 처리 리스트
visited = [False] * n

# 최소 비용 초기값
answer = float('inf')

# DFS 호출: 시작점 0번 도시부터
visited[0] = True  # 시작점 방문 처리
travel(0, 0, 0, 0)

# 결과 출력: 최소 비용
print(answer)
