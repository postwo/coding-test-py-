import sys

# n: 숫자의 개수
n = int(sys.stdin.readline())
# 예: n = 3

# nums: 계산할 숫자 배열
nums = list(map(int, sys.stdin.readline().split(' ')))
# 예: nums = [3, 4, 5]

# operators: 각 연산자(+,-,*,//) 사용 가능 횟수
operators = list(map(int, sys.stdin.readline().split(' ')))
# 예: operators = [1, 0, 1, 0] → '+' 1개, '-' 0개, '*' 1개, '//' 0개

# 전역 변수 초기화: 최소값과 최대값
min_val = 1e9
max_val = -1e9

# 연산 수행 함수
def calculator(operand1, operator, operand2):
    """
    operand1: 왼쪽 피연산자
    operator: 0:+, 1:-, 2:*, 3://
    operand2: 오른쪽 피연산자
    """
    if operator == 0:
        return operand1 + operand2
        # 예: 3+4=7
    if operator == 1:
        return operand1 - operand2
        # 예: 3-4=-1
    if operator == 2:
        return operand1 * operand2
        # 예: 3*4=12
    if operator == 3:
        # 음수 처리: 문제 조건과 동일하게 처리
        if operand1 < 0:
            return - ((-operand1) // operand2)
            # 예: -7//3 = -2
        else:
            return operand1 // operand2
            # 예: 7//3 = 2

# 재귀 함수 정의
def rec_func(k, value):
    """
    k: 현재 nums[k]까지 연산 완료
    value: 현재까지 계산된 값
    """
    global min_val, max_val, operators

    if k == n - 1:
        # 모든 숫자를 다 계산했을 때
        min_val = min(min_val, value)
        max_val = max(max_val, value)
        # 예: value=20 → min_val, max_val 갱신
    else:
        # 가능한 연산자 탐색
        for cand in range(4):
            if operators[cand] >= 1:
                operators[cand] -= 1  # 연산자 사용
                # 다음 숫자와 연산 수행 후 재귀 호출
                rec_func(k + 1, calculator(value, cand, nums[k + 1]))
                operators[cand] += 1  # 연산자 사용 취소(백트래킹)

# 첫 번째 숫자부터 계산 시작
rec_func(0, nums[0])
# nums[0] = 3

# 최종 최대값, 최소값 출력
print(max_val)
print(min_val)

