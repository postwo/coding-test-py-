import sys
input = sys.stdin.readline
# sys.stdin.readline 사용 → 빠른 입력 처리
# 주의: 입력 문자열 끝에 '\n'이 포함되므로 필요 시 strip() 사용 가능

N, M = map(int, input().split())
# N: 배열 크기, M: 구간 합을 구할 횟수
# 예: 입력 "5 3" → N=5, M=3

arr = [0] + list(map(int, input().split()))
# 입력 배열 받기, 1-based index 사용을 위해 앞에 0 추가
# map(int, ...) → 입력 문자열을 정수로 변환
# 예: 입력 "10 20 30 40 50" → arr = [0, 10, 20, 30, 40, 50]

acc = [0] * (N + 1)
# 누적합 저장용 배열 초기화
# acc[i] → 1~i까지 합 저장
# 예: acc = [0,0,0,0,0,0]

for i in range(1, N + 1):
    acc[i] = acc[i - 1] + arr[i]
    # 누적합 계산: 현재 위치까지 합 = 이전까지 합 + 현재 값
    # 예: arr = [0,10,20,30,40,50]
    # acc 계산 과정: acc[1]=10, acc[2]=30, acc[3]=60, acc[4]=100, acc[5]=150

for _ in range(M):
    i, j = map(int, input().split())
    # 구간 [i, j] 입력
    # 예: 입력 "2 4" → i=2, j=4
    print(acc[j] - acc[i - 1])
    # 구간 합 계산: acc[j] - acc[i-1] → [i, j] 합
    # 예: acc[4]-acc[1] = 100-10 = 90
