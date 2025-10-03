class Member:
    # 회원 정보를 저장하는 클래스 정의
    def __init__(self, age: int, name: str, idx: int):
        # 생성자(Constructor) 정의
        # age: 회원 나이, name: 회원 이름, idx: 입력 순서 인덱스
        self.age = age
        # 나이 저장
        self.name = name
        # 이름 저장
        self.idx = idx
        # 입력 순서 저장, 나이가 같을 경우 정렬 시 사용

N = int(input())
# 회원 수 입력
# 예: 입력 "3" → N=3

members = []
# Member 객체를 저장할 리스트 초기화

for i in range(N):
    age, name = input().split()
    # 나이와 이름 입력, 공백으로 구분
    # 예: 입력 "21 Junkyu" → age="21", name="Junkyu"
    members.append(Member(int(age), name, i))
    # Member 객체 생성 후 members 리스트에 추가
    # int(age) → 문자열을 정수로 변환
    # i → 입력 순서를 idx에 저장
    # 예: members[0] = Member(21, "Junkyu", 0)

members.sort(key=lambda x: (x.age, x.idx))
# 정렬 수행
# key=lambda x: (x.age, x.idx) → 튜플 기준 정렬
# 1순위: 나이(age) 오름차순
# 2순위: 입력 순서(idx) 오름차순
# 예: Member(21, "Junkyu",0), Member(21,"Sangkeun",1), Member(20,"Seokjin",2) → 정렬 후: 20 Seokjin, 21 Junkyu, 21 Sangkeun

for member in members:
    print(member.age, member.name)
    # 정렬된 회원 정보를 출력
    # 예: 출력
    # 20 Seokjin
    # 21 Junkyu
    # 21 Sangkeun
