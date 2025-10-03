class Serial:
    # 시리얼 번호 정보를 저장하는 클래스 정의
    def __init__(self, serial: str, sum: int):
        # 생성자(Constructor) 정의
        # serial: 시리얼 번호 문자열, sum: 시리얼 번호에 포함된 숫자의 합
        self.serial = serial
        # 시리얼 번호 문자열 저장
        self.sum = sum
        # 시리얼 번호 내 숫자 합 저장

N = int(input())
# 시리얼 번호 개수 입력
# 예: 입력 "5" → N=5

serials = []
# Serial 객체를 저장할 리스트 초기화

for i in range(N):
    serial = input().strip()
    # 시리얼 번호 입력, 좌우 공백 제거
    # 예: 입력 "ABCD12" → serial="ABCD12"

    total = sum(int(c) for c in serial if c.isdigit())
    # 시리얼 번호 문자열 내 숫자만 추출 후 합 계산
    # int(c) → 문자 숫자를 정수로 변환
    # isdigit() → 문자가 숫자인지 확인
    # 예: serial="AB12C3" → 숫자 '1','2','3' → total=1+2+3=6

    serials.append(Serial(serial, total))
    # Serial 객체 생성 후 리스트에 추가
    # 예: Serial("AB12C3", 6)

serials.sort(key=lambda s: (len(s.serial), s.sum, s.serial))
# 정렬 수행
# 기준 튜플: (문자열 길이, 숫자 합, 시리얼 문자열 사전순)
# 1순위: 시리얼 길이 오름차순
# 2순위: 숫자 합 오름차순
# 3순위: 문자열 사전순
# 예: ["AB12", "ABC1", "A1B2"] → 길이 기준, 합 기준, 사전순으로 정렬

for s in serials:
    print(s.serial)
    # 정렬된 시리얼 번호 출력
    # 예: 출력
    # AB12
    # ABC1
    # A1B2
