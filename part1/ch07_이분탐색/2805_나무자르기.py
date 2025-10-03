N, M = map(int, input().split())
# N: 나무의 수
# M: 필요한 나무 길이
# 예: 입력 "4 7" → N=4, M=7

trees = list(map(int, input().split()))
# 나무 높이 입력
# 예: 입력 "20 15 10 17" → trees = [20, 15, 10, 17]

l, r = 0, max(trees)
# 이분 탐색 초기 범위 설정
# l=0: 톱을 가장 아래로 내릴 때
# r=max(trees): 톱을 나무 최고 높이까지 올릴 때
# 예: max(trees)=20 → l=0, r=20

while l <= r:
    m = (l + r) // 2
    # m: 현재 시도하는 톱 높이
    # 예: m=(0+20)//2=10

    # 톱 높이 m으로 잘랐을 때 얻을 수 있는 나무 길이 계산
    # tree - m → 나무를 m만큼 잘랐을 때 얻는 길이
    # if tree > m → 나무 높이가 m보다 커야 잘림
    total = sum([tree - m for tree in trees if tree > m])
    # 예: trees=[20,15,10,17], m=10 → (20-10)+(15-10)+(17-10)=22

    if total < M:
        # 얻은 나무 길이가 부족 → 톱 높이를 낮춰야 더 많이 자름
        r = m - 1
    else:
        # 얻은 나무 길이가 충분 → 톱 높이를 높여도 가능
        l = m + 1

print(r)
# r: 필요한 나무 길이를 확보할 수 있는 최대 톱 높이
# 예: 출력 15 → 톱을 15로 올리면 7 이상 길이 확보 가능
