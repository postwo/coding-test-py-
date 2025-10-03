# N: 수열 길이, M: 목표 합
N, M = map(int, input().split())
# li: 수열
li = list(map(int, input().split()))
# 예: N=5, M=5, li=[1,2,3,2,1]

next_index = 0        # 오른쪽 포인터
current_sum = 0       # 현재 부분합
ans = 0               # 목표 합을 만족하는 부분수열 개수

# 왼쪽 포인터 x를 기준으로 슬라이딩 윈도우
for x in li:
    # 현재 합이 목표보다 작으면 오른쪽으로 확장
    while current_sum < M and next_index < N:
        current_sum += li[next_index]
        next_index += 1
        # 예: li=[1,2,3,2,1], M=5
        # i=0 → current_sum=0 → 0<5 → add li[0]=1 → current_sum=1
        # next_index=1 → 1<5 → add li[1]=2 → current_sum=3
        # next_index=2 → 3<5 → add li[2]=3 → current_sum=6 → stop

    # 현재 합이 목표와 같으면 ans 증가
    if current_sum == M:
        ans += 1
        # 예: current_sum=5 → ans +=1

    # 왼쪽 포인터 이동 → x를 제거
    current_sum -= x
    # 예: i=0, x=1 → current_sum -=1 → current_sum=5

# 정답 출력
print(ans)
