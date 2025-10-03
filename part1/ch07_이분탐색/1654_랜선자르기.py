K, N = map(int, input().split())
# K: 이미 가지고 있는 랜선 개수
# N: 필요한 랜선 개수
# 예: 입력 "4 11" → K=4, N=11

lans = [int(input()) for _ in range(K)]
# 각 랜선의 길이를 입력받아 리스트로 저장
# 예: 입력 802, 743, 457, 539 → lans = [802, 743, 457, 539]

def calc_count(length):
    # 길이가 length일 때 만들 수 있는 랜선 개수 계산
    cnt = 0
    for lan in lans:
        cnt += (lan // length)
        # lan // length : 해당 랜선에서 length만큼 잘라 만들 수 있는 랜선 수
        # 예: lan=802, length=200 → 802//200 = 4개
    return cnt
    # 예: length=200 → cnt = 4 + 3 + 2 + 2 = 11

l, r = 1, max(lans)
# 이진 탐색 범위 설정
# l=1 : 최소 길이 1
# r=max(lans) : 최대 길이는 가진 랜선 중 가장 긴 것
# 예: max(lans)=802 → r=802

res = -1
# 결과를 저장할 변수, 초기값 -1

while l <= r:
    mid = (l + r) // 2
    # 중간 길이(mid)를 기준으로 이진 탐색
    # 예: l=1, r=802 → mid=(1+802)//2=401

    if calc_count(mid) >= N:
        # mid 길이로 만들 수 있는 랜선 개수가 필요 개수 이상이면
        l = mid + 1
        # 더 긴 랜선 길이로 시도 → 오른쪽 탐색
        res = mid
        # 현재 mid 길이를 후보로 저장
        # 예: calc_count(200)=11 ≥ N=11 → res=200, l=201
    else:
        r = mid - 1
        # 랜선 개수가 부족하면 길이를 줄여야 함 → 왼쪽 탐색

print(res)
# 만들 수 있는 랜선의 최대 길이 출력
# 예: 위 예시 → 출력 200
