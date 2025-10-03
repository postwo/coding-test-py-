import sys

# DFS 함수: end_index = 현재 채워야 하는 위치
def solve(end_index):
    # 문자열 끝까지 채웠으면 출력 후 종료
    if end_index == n:
        for i in range(n):
            print(numbers[i], end='')  # 예: 1213121
        return True  # 정답 발견
    else:
        # 1,2,3 숫자 순회
        for i in range(1, 4):
            numbers[end_index] = i  # 현재 위치 숫자 설정
            if not is_bad(end_index):  # 바로 이전과 같은 패턴이 없으면
                if solve(end_index + 1):  # 재귀 진행
                    return True  # 정답 발견 시 즉시 종료
    return False  # 모든 숫자 시도 후 실패

# 연속된 같은 패턴이 있는지 확인
def is_bad(end_index):
    # 패턴 길이 1부터 (end_index+1)//2 까지 확인
    for i in range(1, (end_index + 1) // 2 + 1):
        is_same = True
        # 뒤에서부터 i길이만큼 이전과 비교
        for j in range(i):
            if numbers[end_index - j] != numbers[end_index - i - j]:
                is_same = False
                break
        if is_same:
            return True  # 바로 이전과 같은 패턴 발견
    return False  # 문제 없으면 False 반환

# 입력: 만들고자 하는 수열 길이
# 예시 입력: 7
n = int(sys.stdin.readline())

# 수열 저장 배열, 최대 80까지 가능 (문제 제한)
numbers = [0] * 80

# DFS 시작
solve(0)
