X = int(input())  # 총 투표 수 입력, 예: 입력 "1000" → X=1000
N = int(input())  # 후보 직원 수 입력, 예: 입력 "3" → N=3

name = [-1] * 26  # 각 알파벳(A~Z)에 대한 후보 상태 저장, -1: 후보 아님, 0 이상: 후보 승인 및 최종 점수, 인덱스: 0='A', 1='B', ..., 25='Z'
lst = []  # 후보별 점수 계산 후 14석 배정을 위한 리스트, 튜플 (점수, 직원 이름) 형태 저장

for i in range(N):
    staff, vote = tuple(input().split())  # 직원 이름(알파벳 한 글자)과 받은 투표 수 입력, 예: 입력 "A 400" → staff='A', vote='400'
    vote = int(vote)  # 문자열 vote를 정수로 변환
    if vote * 20 >= X:  # 받은 투표가 전체 투표의 5% 이상인지 확인, 예: vote=400, X=1000 → 400*20=8000 >= 1000 → 통과
        name[ord(staff) - ord('A')] = 0  # 후보 승인 표시, 최종 점수 초기화 0, ord(staff)-ord('A') → 'A'=0, 'B'=1 등
        for j in range(1, 15):  # 각 후보에 대해 14석 배정 점수 계산
            lst.append((vote / j, staff))  # 예: vote=400 → 400/1, 400/2, ..., 400/14 → lst에 (점수, staff) 추가

lst.sort(key=lambda x: x[0], reverse=True)  # 14석 배정을 위해 점수 기준 내림차순 정렬, x[0]=점수, 예: [(400,'A'),(200,'A'),...]

for i in range(14):
    name[ord(lst[i][1]) - ord('A')] += 1  # 상위 14점에 해당하는 후보에게 1점씩 추가, 최종적으로 name 배열에 후보별 석수 저장, 예: A 후보가 상위 점수 7개 포함 → name[0]=7

for i in range(26):
    if name[i] != -1:
        print(chr(i + ord('A')), name[i])  # 후보인 경우 이름과 최종 점수 출력, chr(i+ord('A')) → 인덱스 0='A', 1='B' ..., 예: 출력 "A 7", "B 5"
