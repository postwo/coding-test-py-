import sys

# 연산자 상수 정의
PLUS = 0
MINUS = 1
MUL = 2
DIV = 3

# DFS 함수: index=현재 숫자 위치, total=현재까지 계산 결과
def solve(index, total):
    global max_val, min_val
    if index == n:  # 모든 숫자를 계산 완료하면
        max_val = max(max_val, total)  # 최대값 갱신
        min_val = min(min_val, total)  # 최소값 갱신
        return

    # 각 연산자 종류에 대해 재귀
    for i in range(4):
        if operators[i] > 0:  # 사용 가능한 연산자가 남아있다면
            operators[i] -= 1  # 연산자 사용
            if i == PLUS:
                solve(index + 1, total + numbers[index])  # 덧셈
            elif i == MINUS:
                solve(index + 1, total - numbers[index])  # 뺄셈
            elif i == MUL:
                solve(index + 1, total * numbers[index])  # 곱셈
            elif i == DIV:
                # 문제 조건: 음수 나눗셈 시 C++14 기준으로 처리
                solve(index + 1, int(total / numbers[index]))  # 정수 나눗셈
            operators[i] += 1  # 백트래킹: 연산자 복구

# 입력: n=숫자 개수
# 예시 입력: "3"
n = int(sys.stdin.readline())

# 입력 숫자 리스트
# 예시 입력: "3 4 5" → numbers = [3,4,5]
numbers = list(map(int, sys.stdin.readline().split()))

# 연산자 개수: [+, -, *, /]
# 예시 입력: "1 0 1 0" → +1개, -0개, *1개, /0개
operators = list(map(int, sys.stdin.readline().split()))

# 최댓값, 최솟값 초기화
max_val = -sys.maxsize
min_val = sys.maxsize

# DFS 호출: 첫 번째 숫자부터 시작
solve(1, numbers[0])

# 결과 출력: 최댓값과 최솟값
print(max_val)
print(min_val)
