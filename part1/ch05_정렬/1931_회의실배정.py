import sys
# sys 모듈 임포트 → stdin.readline 사용 가능
input = sys.stdin.readline
# input() 대신 빠른 입력 처리용 sys.stdin.readline 사용

N = int(input())
# 회의 개수 입력
# 예: 입력 "5" → N=5

li = [tuple(map(int, input().split())) for _ in range(N)]
# N개의 회의 시작시간, 종료시간을 튜플로 리스트에 저장
# map(int, ...) → 문자열 → 정수 변환
# tuple(...) → (start, end) 형태로 변환
# list comprehension → 반복하여 리스트 생성
# 예: 입력
# 1 4
# 2 3
# 3 5
# li = [(1,4),(2,3),(3,5)]

li.sort(key=lambda x:(x[1], x[0]))
# 종료 시간을 기준으로 오름차순 정렬, 종료시간 같으면 시작시간 기준 정렬
# lambda x:(x[1], x[0]) → key 지정
# 예: li = [(2,3),(1,4),(3,5)]

end = -1
# 마지막으로 선택된 회의 종료시간 초기화
res = 0
# 선택된 회의 개수

for pair in li:
    # 회의 리스트 반복
    if end <= pair[0]:
        # 이전 회의 종료시간 ≤ 현재 회의 시작시간이면 선택 가능
        res += 1
        # 선택된 회의 개수 증가
        end = pair[1]
        # 마지막 종료시간 갱신

print(res)
# 선택 가능한 최대 회의 개수 출력
# 예: li = [(2,3),(1,4),(3,5)] → 선택 회의 [(2,3),(3,5)] → res=2
