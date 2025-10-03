T = int(input())
# 목표 합 T 입력
# 예: 입력 "5" → T=5

N = int(input())
li1 = list(map(int, input().split()))
# 첫 번째 수열 길이 N, 요소 입력
# 예: 입력 "1 3 1 2" → li1 = [1,3,1,2]

M = int(input())
li2 = list(map(int, input().split()))
# 두 번째 수열 길이 M, 요소 입력
# 예: 입력 "1 3 2" → li2 = [1,3,2]

part_sums = []
# 첫 번째 수열의 모든 연속 부분합 저장 리스트
for i in range(N):
    cur = 0
    for j in range(i, N):
        cur += li1[j]
        # i번째 인덱스부터 j까지의 연속합 계산
        part_sums.append(cur)
# 예: li1=[1,3,1,2] → 부분합: 1,4,5,7,3,4,6,1,3,2

part_sums.sort()
# 이분탐색을 위해 오름차순 정렬
# 예: [1,1,2,3,3,4,4,5,6,7]

def find_lower_bound_index(x):
    # x 이상이 처음 나오는 위치 반환 (lower bound)
    idx = len(part_sums)
    l, r = 0, len(part_sums) - 1
    while l <= r:
        m = (l + r) // 2
        if part_sums[m] < x:
            l = m + 1
        else:
            r = m - 1
            idx = m
    return idx
# 예: part_sums=[1,1,2,3,3,4,4,5,6,7], x=3 → idx=3

def find_upper_bound_index(x):
    # x 초과가 처음 나오는 위치 반환 (upper bound)
    idx = len(part_sums)
    l, r = 0, len(part_sums) - 1
    while l <= r:
        m = (l + r) // 2
        if part_sums[m] <= x:
            l = m + 1
        else:
            r = m - 1
            idx = m
    return idx
# 예: part_sums=[1,1,2,3,3,4,4,5,6,7], x=3 → idx=5

ans = 0
# 합이 T가 되는 경우의 수 카운트
for i in range(M):
    cur = 0
    for j in range(i, M):
        cur += li2[j]
        # li2에서 i~j 연속 부분합 계산
        to_find = T - cur
        # T가 되기 위해 li1에서 필요한 부분합
        ans += find_upper_bound_index(to_find) - find_lower_bound_index(to_find)
        # lower~upper bound 개수만큼 ans 증가
# 예: li2=[1,3,2], T=5 → li2 부분합: 1,4,2, 5, 3 → li1에서 맞는 부분합 계산 후 합산

print(ans)
# 최종 답안 출력
# 예: 출력 7
