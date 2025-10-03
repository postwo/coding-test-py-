# N: 수열 길이, S: 부분합 최소 값
N, S = map(int, input().split())
# li: 수열
li = list(map(int, input().split()))
# 예: N=10, S=15, li=[5,1,3,5,10,7,4,9,2,8]

next_index = 0          # 오른쪽 포인터: 현재 부분합에 포함될 다음 원소 위치
current_sum = 0         # 현재 부분합
ans = N + 1             # 최소 길이 초기화 (불가능 시 N+1 그대로)

# 왼쪽 포인터 i를 이동하면서 검사
for i in range(N):
    # 부분합이 S 이상이 될 때까지 오른쪽 포인터 이동
    while current_sum < S and next_index < N:
        current_sum += li[next_index]  # 오른쪽 원소 더함
        next_index += 1                # 오른쪽 포인터 이동
        # 예: i=0, current_sum=0 → 더하면서 current_sum 증가

    # 현재 부분합이 S 이상이면 최소 길이 갱신
    if current_sum >= S:
        ans = min(ans, next_index - i)
        # next_index-i → 현재 부분합 길이
        # 예: i=0, next_index=5 → 길이 5

    # 왼쪽 포인터 이동 시 기존 값 제거
    current_sum -= li[i]
    # 예: i=0 이동 후 current_sum -= li[0] → current_sum 줄어듦

# ans가 갱신되지 않았으면 부분합 불가능 → 0 출력, 그렇지 않으면 ans 출력
print(0 if ans == N + 1 else ans)
