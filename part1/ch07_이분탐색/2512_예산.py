N = int(input())
# N: 지방의 수, 즉 예산 요청 개수
# 예: 입력 "4" → N=4

budgets = list(map(int,input().split()))
# 각 지방에서 요청한 예산 리스트 입력
# 예: 입력 "120 110 140 150" → budgets=[120, 110, 140, 150]

M = int(input())
# 총 예산 M 입력
# 예: 입력 "485" → M=485

l, r, ans = 1, max(budgets), -1
# 이분 탐색 초기 범위 설정
# l=1: 최소 배정액
# r=max(budgets): 최대 배정액은 요청액 중 최대
# ans: 최종 배정 상한액 저장용
# 예: budgets=[120,110,140,150] → l=1, r=150

while l <= r:
    mid = (l + r) // 2
    # mid: 현재 시도하는 상한액
    # 예: mid=(1+150)//2=75

    if sum([min(mid, budget) for budget in budgets]) <= M:
        # 각 지방에 mid와 요청액 중 작은 값을 배정하고 총합 계산
        # 예: budgets=[120,110,140,150], mid=100 → sum([100,100,100,100])=400 <= 485
        ans = mid
        # 현재 mid 값 배정 가능 → ans 갱신
        l = mid + 1
        # 더 큰 상한액 시도 위해 l 갱신
    else:
        r = mid - 1
        # 총합 초과 → mid 너무 큼 → r 감소

print(ans)
# 최종 배정 상한액 출력
# 예: budgets=[120,110,140,150], M=485 → 출력: 127
# 각 지방에 최대 127까지 배정 가능, 총합 <= M
