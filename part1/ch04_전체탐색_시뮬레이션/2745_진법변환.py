N, B = input().split()
# 입력: N은 B진수 문자열, B는 진법
# 예: 입력 "1A 16" → N="1A", B="16"
B = int(B)
# 문자열 B를 정수로 변환
# 예: B = 16

num_dec = 0
# 결과를 10진수로 저장할 변수 초기화
# 예: N="1A" → num_dec=0에서 시작

for digit in N:
    # N의 각 자리수를 순서대로 처리
    # 예: N="1A" → 첫 digit='1', 두 번째 digit='A'
    num_dec *= B
    # 기존 num_dec을 B진수 자리만큼 이동
    # 예: 첫 digit='1', num_dec=0*16=0

    if '0' <= digit <= '9':
        num_dec += int(digit)
        # 0~9 숫자 처리
        # 예: digit='1' → num_dec=0+1=1
    else:
        num_dec += 10 + ord(digit) - ord('A')
        # A~Z 문자를 10~35로 처리
        # ord(digit) - ord('A') → 0부터 시작
        # +10 → 10~35 대응
        # 예: digit='A' → ord('A')-ord('A')=0 → +10 → num_dec += 10 → num_dec=1*16+10=26

print(num_dec)
# 최종 10진수 결과 출력
# 예: N="1A", B=16 → 출력 26