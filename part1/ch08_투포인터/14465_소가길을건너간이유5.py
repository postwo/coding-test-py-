# N: 전체 칸 수, K: 연속으로 설치할 수 있는 칸 수, B: 고장난 칸 개수
N, K, B = map(int, input().split())
# 예: N=5, K=3, B=2

# 고장 여부를 표시할 리스트 생성, 1이면 고장
is_broken = [0] * (N + 1)  # 1-indexed
# 예: is_broken = [0,0,0,0,0,0]

# 고장난 칸 입력, 해당 인덱스를 1로 표시
for _ in range(B):
    is_broken[int(input())] = 1
# 예: 입력 칸 2,5 → is_broken = [0,0,1,0,0,1]

# 누적합 배열 생성: acc_broken[i] = 1~i번째 칸까지 고장 수
acc_broken = [0] * (N + 1)
for i in range(1, N + 1):
    acc_broken[i] = acc_broken[i - 1] + is_broken[i]
# 예: acc_broken = [0,0,1,1,1,2]

# 최소 고장난 칸 초기값: K (최악의 경우 모두 고장)
ans = K

# 모든 연속 K칸 구간 검사
for i in range(1, N - K + 2):  # 1~N-K+1
    # 구간 i~i+K-1까지 고장 수 계산
    broken_in_window = acc_broken[i + K - 1] - acc_broken[i - 1]
    # 최소값 갱신
    ans = min(ans, broken_in_window)
    # 예: i=1 → sum=acc[3]-acc[0]=1 → ans=min(3,1)=1
    #      i=2 → sum=acc[4]-acc[1]=1 → ans=min(1,1)=1
    #      i=3 → sum=acc[5]-acc[2]=1 → ans=min(1,1)=1

# 결과 출력
print(ans)
