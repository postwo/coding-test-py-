import sys
# sys 모듈 임포트 → stdin.readline 사용 가능
input = sys.stdin.readline
# input() 대신 빠른 입력 처리용 sys.stdin.readline 사용

N = int(input())
# 입력되는 정수 개수 N
# 예: 입력 "5" → N=5

li = list(map(int, input().split()))
# 공백으로 구분된 정수들을 리스트로 변환
# map(int, ...) → 문자열 → 정수 변환
# list(...) → map 객체를 리스트로 변환
# 예: 입력 "40 10 20 40 30" → li = [40, 10, 20, 40, 30]

st = sorted(set(li))
# 중복 제거 후 오름차순 정렬 → 좌표 압축 기준값
# set(li) → 중복 제거
# sorted(...) → 정렬
# 예: li = [40, 10, 20, 40, 30] → set(li) = {10,20,30,40} → sorted → [10,20,30,40]

dic = {num: i for i, num in enumerate(st)}
# 좌표 압축 딕셔너리 생성
# key: 원래 값 num, value: 압축된 값 i(0부터 시작)
# enumerate(st) → index와 값을 동시에 가져옴
# 예: st = [10,20,30,40] → dic = {10:0, 20:1, 30:2, 40:3}

print(' '.join([str(dic[num]) for num in li]))
# 원래 리스트 li의 각 값들을 압축값으로 변환 후 출력
# ' '.join(...) → 리스트를 공백 기준 문자열로 합치기
# str(dic[num]) → 정수 압축값을 문자열로 변환
# 예: li = [40,10,20,40,30] → dic 변환 → [3,0,1,3,2] → 출력: "3 0 1 3 2"
