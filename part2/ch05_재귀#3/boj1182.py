import sys

# DFS를 이용한 부분수열 탐색
# index: 현재 고려 중인 숫자의 인덱스
# total: 현재까지 선택된 숫자들의 합
def solve(index, total):
    global answer
    # 모든 숫자를 다 고려했으면 종료
    if index == len(numbers):
        return
    # 현재 숫자를 선택했을 때 합이 s와 같으면 정답 1 증가
    if total + numbers[index] == s:
        answer += 1
    # 현재 숫자를 선택하지 않는 경우
    solve(index + 1, total)
    # 현재 숫자를 선택하는 경우
    solve(index + 1, total + numbers[index])

# 입력: n=숫자 개수, s=목표 합
# 예시 입력: "5 0" → n=5, s=0
n, s = map(int, sys.stdin.readline().split())

# 선택 가능한 숫자 리스트
# 예시 입력: "-7 -3 -2 5 8" → numbers = [-7,-3,-2,5,8]
numbers = list(map(int, sys.stdin.readline().split()))

# 정답 카운트
answer = 0

# DFS 호출: 인덱스 0부터 시작, 초기 합 0
solve(0, 0)

# 최종 정답 출력: 부분수열 합이 s인 경우의 수
print(answer)
