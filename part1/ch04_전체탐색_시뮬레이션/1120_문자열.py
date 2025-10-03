A, B = input().split()
# 두 문자열 입력
# A: 부분 문자열
# B: 비교 대상 문자열
# 예: 입력 "aba zaba" → A="aba", B="zaba"

res = 50
# 최소 변경 횟수를 저장할 변수
# 초기값은 충분히 큰 수로 설정
# 예: 최대 문자열 길이 50 가정

for i in range(len(B) - len(A) + 1):
    # B에서 A와 길이가 같은 부분 문자열을 차례대로 비교
    # len(B) - len(A) + 1 → 가능한 시작 인덱스 수
    # 예: A="aba", B="zaba" → i=0,1

    cnt = 0
    # 현재 위치에서 다른 문자 수 카운트

    for j in range(len(A)):
        if A[j] != B[i + j]:
            cnt += 1
            # A[j]와 B[i+j]가 다르면 변경 필요
            # 예: i=0 → 비교 "aba" vs "zab" → cnt 증가

    res = min(res, cnt)
    # 최소 변경 횟수 갱신
    # 예: i=0 cnt=2, i=1 cnt=1 → res=1

print(res)
# 최소 변경 횟수 출력
# 예: A="aba", B="zaba" → 출력 1