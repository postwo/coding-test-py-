N, C = map(int,input().split())
# N: 집 개수, C: 공유기 설치 개수 입력
# 예: 입력 "5 3" → N=5, C=3

li = sorted([int(input()) for _ in range(N)])
# 각 집의 좌표 입력 후 정렬
# 예: 입력 "1 2 8 4 9" → li = [1, 2, 4, 8, 9]

def calc_count(dist):
    # dist: 공유기 간 최소 거리
    past_x, cnt = li[0], 1
    # past_x: 마지막으로 공유기 설치한 집 좌표
    # cnt: 설치한 공유기 개수
    for i in range(1, N):
        if li[i] - past_x >= dist:
            # 현재 집과 마지막 설치 집의 거리 >= dist이면 설치 가능
            past_x = li[i]
            cnt += 1
    return cnt
    # dist로 설치 가능한 공유기 개수 반환
# 예: li=[1,2,4,8,9], dist=3 → 설치 위치 1,4,8 → return 3

l, r = 1, (li[N - 1] - li[0]) // (C - 1)
# l: 최소 거리 1, r: 최대 거리 (끝집 - 첫집) // (C-1)
# 예: li=[1,2,4,8,9], C=3 → r = (9-1)//2 = 4

while l <= r:
    mid = (l + r) // 2
    # mid: 현재 탐색할 최소 거리
    if calc_count(mid) >= C:
        # mid 거리 이상으로 C개 설치 가능하면 더 큰 거리 탐색
        l = mid + 1
    else:
        # 설치 불가하면 더 작은 거리 탐색
        r = mid - 1
print(r)
# 마지막으로 가능한 최대 최소 거리 r 출력
# 예: li=[1,2,4,8,9], C=3 → 최대 최소 거리 3 → 출력 3
