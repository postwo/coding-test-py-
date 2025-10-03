import sys
# sys 모듈 임포트 → stdin.readline 사용 가능
input = sys.stdin.readline
# input() 대신 빠른 입력 처리용 sys.stdin.readline 사용

N = int(input())
# 정수 개수 입력
# 예: 입력 "5" → N=5

arr = [int(input()) for _ in range(N)]
# N개의 정수를 입력받아 리스트에 저장
# list comprehension 사용
# int(input()) → 문자열 입력을 정수로 변환
# 예: 입력
# 5
# 3
# 1
# 4
# 2
# arr = [5,3,1,4,2]

arr.sort()
# 리스트 오름차순 정렬
# sort() → 리스트 자체를 정렬
# 예: arr = [1,2,3,4,5]

for i in range(N):
    print(arr[i])
    # 정렬된 리스트 요소 하나씩 출력
    # 예: 출력
    # 1
    # 2
    # 3
    # 4
    # 5
