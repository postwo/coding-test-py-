class Message:
    # 메시지 클래스 정의 → 숫자와 원래 입력 순서 저장
    def __init__(self, num: int, idx: int):
        self.num = num  # 메시지 숫자
        self.idx = idx  # 입력 순서(0-based 인덱스)

class Frequency:
    # 빈도 클래스 정의 → 숫자, 등장 횟수, 첫 등장 인덱스 저장
    def __init__(self, num: int, count: int, first_idx: int):
        self.num = num        # 메시지 숫자
        self.count = count    # 등장 횟수
        self.first_idx = first_idx  # 첫 등장 인덱스

N, C = map(int, input().split())
# N: 메시지 개수, C: 최대 숫자 범위(사용하지는 않음)
# 예: 입력 "5 3" → N=5, C=3

arr = list(map(int, input().split()))
# 메시지 숫자 입력 → 리스트 변환
# 예: 입력 "2 1 2 2 3" → arr = [2,1,2,2,3]

messages = []
# Message 객체 리스트
frequencies = []
# Frequency 객체 리스트

for i in range(N):
    messages.append(Message(arr[i], i))
    # 각 메시지와 입력 순서를 Message 객체로 저장
    # 예: i=0 → Message(2,0), i=1 → Message(1,1) ...

messages.sort(key=lambda m: (m.num, m.idx))
# 숫자 기준 오름차순 정렬, 숫자가 같으면 입력 순서 유지
# lambda m: (m.num, m.idx) → 정렬 기준
# 예: messages = [(1,1),(2,0),(2,2),(2,3),(3,4)]

frequencies.append(Frequency(messages[0].num, 1, messages[0].idx))
# 첫 숫자 등장 기록 → count=1, 첫 등장 idx 저장
# 예: Frequency(num=1, count=1, first_idx=1)

for i in range(1, N):
    if messages[i].num != messages[i - 1].num:
        # 이전 숫자와 다르면 새로운 Frequency 추가
        frequencies.append(Frequency(messages[i].num, 0, messages[i].idx))
    frequencies[-1].count += 1
    # 현재 숫자 등장 횟수 증가

frequencies.sort(key=lambda f: (-f.count, f.first_idx))
# 등장 횟수 내림차순, 등장 횟수 같으면 첫 등장 순서 기준
# lambda f: (-f.count, f.first_idx)
# 예: frequencies = [Frequency(2,3,0), Frequency(1,1,1), Frequency(3,1,4)]

for freq in frequencies:
    print((str(freq.num) + ' ') * freq.count, end='')
    # 각 숫자를 count만큼 반복 출력
    # end='' → 줄바꿈 없이 이어서 출력
    # 예: Frequency(2,3,0) → "2 2 2 " 출력

print()
# 마지막 줄바꿈
# 전체 출력 예: "2 2 2 1 3 "
