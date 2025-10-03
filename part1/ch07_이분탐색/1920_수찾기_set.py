N = int(input())
# N: 가지고 있는 숫자 개수 입력
# 예: 입력 "5" → N = 5

st = set(map(int,input().split()))
# 입력된 숫자를 set으로 변환
# set() 사용 이유: 탐색 시 O(1)로 매우 빠름
# 예: 입력 "4 1 5 2 3" → st = {1, 2, 3, 4, 5}

M = int(input())
# M: 찾고자 하는 숫자 개수 입력
# 예: 입력 "5" → M = 5

for i in map(int,input().split()):
    # 입력된 숫자를 하나씩 확인
    print(int(i in st))
    # i가 st 안에 있으면 True → int(True) = 1, 없으면 False → int(False) = 0
# 예: st = {1,2,3,4,5}, 입력 "1 3 7 9 5" → 출력: 1 1 0 0 1
