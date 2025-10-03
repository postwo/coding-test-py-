N = int(input())
# N: 가지고 있는 숫자 개수 입력
# 예: 입력 "5" → N=5

li = sorted(list(map(int,input().split())))
# 입력된 숫자를 리스트로 받고 정렬
# 예: 입력 "4 1 5 2 3" → li=[1,2,3,4,5]

def is_exist(A):
    # A가 li 안에 존재하는지 확인하는 이진 탐색 함수
    left, right = 0, N - 1
    # 탐색 범위: 리스트 시작(0) ~ 끝(N-1)
    while left <= right:
        mid = (left + right) // 2
        # 중간 인덱스 계산
        if li[mid] < A:
            left = mid + 1
            # 중간 값보다 찾는 값이 크면 오른쪽 절반 탐색
        elif li[mid] > A:
            right = mid - 1
            # 중간 값보다 찾는 값이 작으면 왼쪽 절반 탐색
        else:
            return 1
            # 중간 값이 찾는 값과 같으면 존재 → 1 반환
    return 0
    # 끝까지 못 찾으면 존재하지 않음 → 0 반환
# 예: li=[1,2,3,4,5], A=3 → mid=2 → li[2]=3 → return 1
# 예: li=[1,2,3,4,5], A=6 → mid=2 → li[2]=3 < 6 → left=3, mid=3 → li[3]=4 < 6 → left=4, mid=4 → li[4]=5 <6 → left=5 → left>right → return 0

M = int(input())
# M: 찾고자 하는 숫자 개수
# 예: 입력 "5" → M=5

for i in map(int,input().split()):
    # 입력된 숫자를 하나씩 확인
    print(is_exist(i))
    # 존재하면 1, 존재하지 않으면 0 출력
# 예: li=[1,2,3,4,5], 입력 "1 3 7 9 5" → 출력: 1 1 0 0 1
