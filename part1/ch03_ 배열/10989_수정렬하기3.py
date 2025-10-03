import sys
input = sys.stdin.readline
# sys.stdin.readline() : 표준 입력을 빠르게 읽어오는 함수
# input() 대신 쓰면 속도가 훨씬 빠름 (특히 N이 클 때 유리)
# 예: input()은 한 줄 입력 읽고 개행문자(\n) 제거하는 과정이 느린데,
# sys.stdin.readline()은 C 방식으로 바로 읽어서 더 빠름.


N = int(input())
# 정수 N 입력받음 → 정렬할 숫자의 개수
# 예: N = 7


arr = [0] * 10001
# 0으로 초기화된 길이 10001짜리 리스트 생성
# 인덱스 0~10000 사용 (숫자의 최대값 10000 때문)
# arr[i] : 숫자 i가 입력에서 몇 번 등장했는지를 저장할 용도
# 예: arr[5] = 3 → 숫자 5가 3번 등장


for _ in range(N):
    arr[int(input())] += 1
    # 입력받은 숫자에 해당하는 인덱스를 1 증가
    # 즉, 각 숫자의 등장 횟수를 카운트
    # 예: 입력 1, 3, 2, 2, 5, 3, 1
    # → arr[1]=2, arr[2]=2, arr[3]=2, arr[5]=1


for i in range(1, 10001):
    while arr[i] > 0:
        print(i)
        arr[i] -= 1
        # arr[i]가 0이 될 때까지 i 출력
        # 즉, 입력된 횟수만큼 그 숫자를 출력
        # 예: arr[1]=2 → 1 두 번 출력
        # arr[2]=2 → 2 두 번 출력
        # arr[3]=2 → 3 두 번 출력
        # arr[5]=1 → 5 한 번 출력