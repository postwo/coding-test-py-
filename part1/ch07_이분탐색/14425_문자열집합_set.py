N, M = map(int, input().split())
# N: 내 단어장 단어 수
# M: 확인할 단어 수
# 예: 입력 "5 3" → N=5, M=3

st = set(input().rstrip() for _ in range(N))
# 입력받은 N개의 단어를 set으로 저장
# input().rstrip() : 한 줄 입력 후 오른쪽 공백 제거
# set() : 중복 제거 및 O(1) 평균 탐색 시간 제공
# 예: 입력 "apple", "banana", "carrot", "date", "egg" → {'apple','banana','carrot','date','egg'}

cnt = 0
# 존재하는 단어 개수를 세기 위한 변수

for x in [input().rstrip() for _ in range(M)]:
    # M개의 확인할 단어를 입력받아 리스트 생성
    if x in st:
        cnt += 1
        # set에 존재하면 카운트 증가
        # 예: x='banana', st={'apple','banana','carrot','date','egg'} → 존재 → cnt +=1

print(cnt)
# 존재하는 단어 개수 출력
# 예: 입력 "banana","fig","egg" → 'banana'와 'egg' 존재 → 출력 2
