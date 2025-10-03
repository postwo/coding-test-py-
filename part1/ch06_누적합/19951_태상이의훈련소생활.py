import sys
input = sys.stdin.readline
# sys.stdin.readline : 입력 속도를 빠르게 하기 위해 사용
# 예: 입력 "5 3\n" → input()으로 받으면 문자열 "5 3\n" 반환

N, M = map(int, input().split())
# N: 배열 길이, M: 연속 구간에 값 더하는 횟수
# map(int, input().split()) : 입력을 공백 기준으로 나누어 정수로 변환
# 예: 입력 "5 3" → N=5, M=3

li = [[0] * (N + 1)] + list(map(int, input().split()))
# 원래 배열 입력 + 1-based index 편의를 위해 padding
# [[0]*(N+1)] : dummy 0행 추가
# 예: 입력 "1 2 3 4 5" → li = [[0,0,0,0,0,0], 1,2,3,4,5] (형태 수정 필요)
# 실제로는 li = [0] + list(map(int, input().split()))가 올바름

acc = [0] * (N + 2)
# 차분 배열(diff array) 초기화
# acc[i]에 값 추가하면 i번째 이후 구간 반영 가능
# +2: b+1 인덱스 접근을 위해

for _ in range(M):
    a, b, k = map(int, input().split())
    # a~b 구간에 k만큼 더하는 명령
    acc[a] += k
    acc[b + 1] -= k
    # 차분 배열을 활용 → 누적합으로 구간 합 적용
    # 예: a=2, b=4, k=3 → acc[2]+=3, acc[5]-=3

sum = 0
# 누적합 변수
for i in range(1, N + 1):
    sum += acc[i]
    # 현재 인덱스까지의 누적합 계산
    print(li[i] + sum, end=' ')
    # 원래 배열 값 + 누적합 출력
    # 예: li=[0,1,2,3,4,5], acc 적용 후
    # 출력: "1 5 7 9 5 " (예시)
