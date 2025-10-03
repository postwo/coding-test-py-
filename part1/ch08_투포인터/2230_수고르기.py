# N: 과일(또는 점) 개수, M: 최소 거리 조건
N, M = map(int, input().split())
# arr: 과일 위치 리스트
arr = [int(input()) for _ in range(N)]

# 정렬: 두 포인터 탐색을 위해 오름차순 정렬
arr.sort()
# 예: arr=[1, 3, 4, 7, 9] → sorted 그대로

# ans_diff: 현재까지 찾은 최소 거리 차이, 초기값은 가장 큰 거리 차
ans_diff = arr[N - 1] - arr[0]

right = 0  # 오른쪽 포인터 초기화
for left in range(N):
    # 두 포인터(right) 이동: left 기준 최소 거리 M 이상이 될 때까지
    while right < N - 1 and arr[right] - arr[left] < M:
        right += 1
    # 현재 구간 거리 차이 계산
    diff = arr[right] - arr[left]
    # 최소 거리 조건을 만족하면 ans_diff 갱신
    if diff >= M:
        ans_diff = min(ans_diff, diff)

# 결과 출력: 조건을 만족하는 최소 거리
print(ans_diff)
