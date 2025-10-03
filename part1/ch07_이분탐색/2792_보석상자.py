N, M = map(int, input().split())
# N: 필요한 상자 개수
# M: 보석 종류 수
# 예: 입력 "7 3" → N=7, M=3

jewels = [int(input()) for _ in range(M)]
# 각 보석 종류별 개수 입력
# 예: 입력 15, 20, 10 → jewels = [15, 20, 10]

l, r = 1, max(jewels)
# 이분 탐색 초기 범위 설정
# l=1: 최소 크기 (보석 1개씩 넣는 경우)
# r=max(jewels): 최대 크기 (보석 한 상자에 다 넣는 경우)
# 예: jewels=[15,20,10] → l=1, r=20

while l < r:
    mid = (l + r) // 2
    # mid: 현재 시도하는 상자 크기
    # 예: mid=(1+20)//2=10

    # 각 보석 종류별 필요한 상자 개수 계산
    # jewel // mid → mid 크기로 꽉 채워 넣을 때 상자 개수
    # int(jewel % mid != 0) → 나머지 있으면 상자 하나 더 필요
    total_boxes = sum([jewel // mid + int(jewel % mid != 0) for jewel in jewels])
    # 예: jewels=[15,20,10], mid=10 → total_boxes=2+2+1=5

    if total_boxes <= N:
        # 현재 mid 크기로 모든 보석을 N개 이하 상자에 담을 수 있음
        r = mid
        # 더 작은 상자 크기도 가능 → r 줄임
    else:
        l = mid + 1
        # 현재 mid로는 상자가 부족 → 더 큰 상자 필요 → l 증가

print(r)
# 최소 상자 크기 출력
# 예: jewels=[15,20,10], N=7 → 출력: 6
# 6개 크기 상자 사용 시 모든 보석을 7개 이하 상자에 담을 수 있음
