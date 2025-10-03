import sys
input = sys.stdin.readline

N, M = map(int, input().split())
# N: 하루 동안 사용 기록 수
# M: 인출 횟수 제한
# 예: 입력 "5 3" → N=5, M=3

use_amounts = [int(input()) for _ in range(N)]
# 매일 사용 금액 입력
# 예: 입력 "100 400 300 100 500" → use_amounts=[100,400,300,100,500]

def is_possible(mid):
    # mid: 시도하는 인출 금액
    draw_cnt, current_amount = 1, mid
    # draw_cnt: 현재까지 사용한 인출 횟수
    # current_amount: 현재 인출 금액 잔액
    for use_amount in use_amounts:
        current_amount -= use_amount
        # 현재 일 사용금액 차감
        if current_amount < 0:
            # 잔액 부족 → 새로운 인출 필요
            current_amount = mid - use_amount
            draw_cnt += 1
    return draw_cnt <= M
    # 인출 횟수가 제한보다 적거나 같으면 가능

l, r = max(use_amounts), sum(use_amounts)
# 이분 탐색 초기 범위
# l = 가장 큰 하루 사용량 → 최소 인출 금액
# r = 모든 사용량 합 → 최대 인출 금액
# 예: max(use_amounts)=500, sum=1400 → l=500, r=1400

while l < r:
    mid = (l + r) // 2
    # mid: 현재 시도하는 인출 금액
    if is_possible(mid):
        # mid 금액으로 제한 내 인출 가능 → 인출 금액 줄여도 가능
        r = mid
    else:
        # mid 금액으로는 제한 내 인출 불가 → 인출 금액 올려야 가능
        l = mid + 1

print(l)
# 최소 인출 금액 출력
# 예: 출력 600 → 하루 사용량 기반으로 3번 인출 제한 안에서 가능한 최소 인출 금액
