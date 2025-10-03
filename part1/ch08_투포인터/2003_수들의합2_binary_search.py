# N: 수열 길이, M: 목표 합
N, M = map(int, input().split())
# li: 수열, 1-based index로 사용하기 위해 앞에 0 추가
li = [0] + list(map(int, input().split()))
# 예: N=5, M=5, li=[0,1,2,3,2,1]

# acc: 누적합 배열 생성
acc = [0] * (N + 1)
for i in range(1, N + 1):
    acc[i] = acc[i - 1] + li[i]
    # 예: li=[0,1,2,3,2,1] → acc=[0,1,3,6,8,9]

ans = 0  # 목표 합을 만드는 부분수열 개수

# 각 시작 인덱스 i에 대해 이진 탐색
for i in range(1, N + 1):
    l, r = i, N  # 탐색 범위: i~N
    while l <= r:
        m = (l + r) // 2
        current_sum = acc[m] - acc[i - 1]  # 부분합 계산
        # 예: i=1, m=3 → current_sum=acc[3]-acc[0]=6

        if current_sum > M:
            r = m - 1  # 현재 합이 M보다 크면 오른쪽 범위를 줄임
        elif current_sum < M:
            l = m + 1  # 현재 합이 M보다 작으면 왼쪽 범위를 늘림
        else:
            ans += 1   # 현재 합이 M과 같으면 ans 증가
            break      # 더 이상 탐색할 필요 없음

# 결과 출력
print(ans)
