# N: 수열 길이, S: 부분합 최소 값
N, S = map(int, input().split())
# li: 수열, 1-indexed 처리 위해 맨 앞에 0 추가
li = [0] + list(map(int, input().split()))
# 예: N=10, S=15, li=[0,5,1,3,5,10,7,4,9,2,8]

# acc: 누적합 배열, acc[i] = li[1] + li[2] + ... + li[i]
acc = [0] * (N + 1)
for i in range(1, N + 1):
    acc[i] = acc[i - 1] + li[i]
    # acc[i] = acc[i-1] + li[i] → 1~i까지 합
    # 예: acc[1]=5, acc[2]=6, acc[3]=9, acc[4]=14 ...

ans = N + 1  # 최소 길이 초기화 (불가능 시 N+1)

# 왼쪽 포인터 i를 기준으로 이분 탐색 수행
for i in range(1, N + 1):
    l, r = i, N  # 오른쪽 탐색 범위
    while l <= r:
        m = (l + r) // 2                 # 중간 위치
        current_sum = acc[m] - acc[i - 1]  # 부분합 계산 (i~m)
        # 예: i=1, m=4 → current_sum=acc[4]-acc[0]=14

        if current_sum >= S:             # 부분합이 S 이상이면 길이 갱신
            ans = min(ans, m - i + 1)
            r = m - 1                    # 더 짧은 길이 탐색 위해 오른쪽 범위 축소
        else:
            l = m + 1                    # 부분합이 S보다 작으면 오른쪽 확장

# ans가 갱신되지 않았으면 부분합 불가능 → 0 출력, 그렇지 않으면 ans 출력
print(0 if ans == N + 1 else ans)
