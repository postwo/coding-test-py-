import sys
input = sys.stdin.readline
# 표준 입력을 빠르게 읽기 위해 sys.stdin.readline 사용
# input()과 차이점: readline()은 개행문자(\n) 포함 → 필요 시 rstrip() 사용
# 예: 입력 "apple\n" → readline() → "apple\n"

N = int(input())
# 단어 수 입력
# 예: 입력 "5" → N=5

lst = list([input().rstrip() for _ in range(N)])
# N개의 단어를 입력받아 리스트로 저장
# rstrip() → 입력 문자열 끝 개행 문자 제거
# 예: 입력 ["apple\n","bat\n","banana\n","apple\n","ant\n"] → lst = ['apple','bat','banana','apple','ant']

lst.sort(key=lambda x: (len(x), x))
# 리스트 정렬
# key=lambda x: (len(x), x) → 튜플 기준 정렬
# 1순위: 단어 길이(len(x)) 오름차순
# 2순위: 단어 사전순(x) 오름차순
# 예: ['apple','bat','banana','apple','ant'] → 정렬 후 ['bat','ant','apple','apple','banana']

print(lst[0])
# 정렬 후 첫 번째 단어 출력
# 예: lst[0]='bat' → 출력: bat

for i in range(1, N):
    if lst[i - 1] != lst[i]:
        # 이전 단어와 다를 경우에만 출력 → 중복 제거
        # 예: lst=['bat','ant','apple','apple','banana']
        # 출력 순서: bat, ant, apple, banana
        print(lst[i])
