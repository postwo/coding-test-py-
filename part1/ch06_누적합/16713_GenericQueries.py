import sys
input = sys.stdin.readline
# sys.stdin.readline 사용 → 빠른 입력 처리
# 주의: 입력 문자열 끝에 '\n' 포함

N, Q = map(int, input().split())
# N: 배열 크기, Q: 쿼리 수
# 예: 입력 "5 3" → N=5, Q=3

arr = [0] + list(map(int, input().split()))
# 배열 입력, 1-based index 편의를 위해 앞에 0 추가
# map(int, ...) → 문자열을 정수로 변환
# 예: 입력 "3 5 2 7 1" → arr = [0,3,5,2,7,1]

acc = [0] * (N + 1)
# XOR 누적합 저장용 배열 초기화
# acc[i] = arr[1] ^ arr[2] ^ ... ^ arr[i]

for i in range(1, N + 1):
    acc[i] = acc[i - 1] ^ arr[i]
    # XOR 누적합 계산
    # acc[i] = 이전까지 XOR ^ 현재 값
    # XOR 특징: a ^ a = 0, a ^ 0 = a
    # 예: arr=[3,5,2,7,1]
    # acc[1] = 3, acc[2]=3^5=6, acc[3]=6^2=4, acc[4]=4^7=3, acc[5]=3^1=2

ans = 0
# 모든 쿼리 결과를 XOR 연산으로 최종 합산

for _ in range(Q):
    s, e = map(int, input().split())
    # 쿼리 입력: 구간 [s,e]
    # 예: "2 4" → s=2, e=4
    ans ^= acc[e] ^ acc[s - 1]
    # 구간 XOR 계산: [s,e] = acc[e] ^ acc[s-1]
    # XOR 누적합 활용 시 O(1) 계산 가능
    # 예: acc[4]^acc[1] = 3^3 = 0 → 구간 2^3^4 = 0

print(ans)
# 모든 쿼리 결과 XOR 출력
# 예: 여러 쿼리를 모두 XOR로 합산한 최종 값
