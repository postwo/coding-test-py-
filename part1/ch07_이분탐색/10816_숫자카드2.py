import sys
# sys 모듈을 사용하여 빠른 입력 처리
# import bisect # 표준 라이브러리 bisect 사용 시 주석 처리 가능
input = sys.stdin.readline
# sys.stdin.readline : 입력 속도를 빠르게 하기 위해 사용
# 예: 입력 "5\n" → 문자열 "5\n" 반환

N = int(input())
# N: 숫자 카드 배열의 크기
# 예: 입력 "10" → N = 10

li = sorted(list(map(int, input().split())))
# list(map(int, input().split())) : 공백 기준 입력값을 정수 리스트로 변환
# sorted() : 정렬
# 예: 입력 "1 4 2 2 5 3 2 1 4 3" → li = [1,1,2,2,2,3,3,4,4,5]

def find_lower_bound_idx(x):
    # x보다 크거나 같은 첫 번째 원소의 인덱스 찾기 (lower bound)
    idx = len(li)
    l, r = 0, len(li) - 1
    # l,r : 이진 탐색 범위 초기화

    while l <= r:
        m = (l + r) // 2
        # m: 중간 인덱스
        if li[m] < x:
            l = m + 1
            # li[m]이 x보다 작으면 왼쪽 구간 제외
        else:
            r = m - 1
            idx = m
            # li[m] >= x인 경우, 가능한 최소 인덱스 후보 갱신 후 오른쪽 구간 제외
    return idx
    # 예: li=[1,2,2,3,4], x=2 → return 1 (첫 2 위치)

def find_upper_bound_idx(x):
    # x보다 큰 첫 번째 원소의 인덱스 찾기 (upper bound)
    idx = len(li)
    l, r = 0, len(li) - 1
    # l,r : 이진 탐색 범위 초기화

    while l <= r:
        m = (l + r) // 2
        if li[m] <= x:
            l = m + 1
            # li[m] <= x 이면 오른쪽 구간 탐색
        else:
            r = m - 1
            idx = m
            # li[m] > x인 경우, 가능한 최소 인덱스 후보 갱신
    return idx
    # 예: li=[1,2,2,3,4], x=2 → return 3 (첫 3 위치)

M = int(input())
# M: 확인할 수의 개수
# 예: 입력 "8" → M=8

for num in map(int, input().split()):
    # map(int, input().split()) : 확인할 수들을 정수로 변환
    print(find_upper_bound_idx(num) - find_lower_bound_idx(num), end=' ')
    # upper - lower → num이 li에 몇 번 등장했는지 계산
    # 예: li=[1,1,2,2,2,3,3,4,4,5], num=2 → 3번 등장 → 출력 "3"
    # end=' ' : 출력 공백으로 구분

    # 참고: bisect 모듈 사용 시
    # print(bisect.bisect_right(li, num) - bisect.bisect_left(li, num), end=' ')
    # bisect_left: lower bound, bisect_right: upper bound
