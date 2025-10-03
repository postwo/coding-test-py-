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

# 초기 구간: 1~K까지 고장 수 계산
broken_cnt = sum(is_broken[1:K+1])
# 예: sum([0,1,0]) = 1
ans = broken_cnt  # 최소값 초기화

# 슬라이딩 윈도우로 연속 K칸 구간 검사
for i in range(2, N - K + 2):  # i: 구간 시작 인덱스 (1-indexed)
    # 이전 구간에서 빠진 칸(i-1), 새로 들어온 칸(i+K-1) 갱신
    broken_cnt += is_broken[i + K - 1] - is_broken[i - 1]
    # 최소값 갱신
    ans = min(ans, broken_cnt)
    # 예: i=2 → broken_cnt = 1 + is_broken[4]-is_broken[1] = 1 + 0-0 = 1

# 결과 출력
print(ans)
