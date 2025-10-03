# 각 숫자가 이미 사용되었는지 체크 (-1: 사용 불가/미사용)
check = [-1] * 101

# 입력 문자열 받기
# 예시 입력: 1234567891011
input_str = input()
input_len = len(input_str)

# n 계산: 길이가 9 이하이면 그대로, 10 이상이면 9 이후는 두 자리 수
# 예시: len=13 -> n = 9 + (13-9)//2 = 11
if input_len > 9:
    n = 9 + (input_len - 9) // 2
else:
    n = input_len

# 1~n까지 사용 가능한 상태 0으로 초기화
for i in range(1, n + 1):
    check[i] = 0

# 정답을 담을 리스트
answer = []

# DFS 함수 정의: index = 현재 문자열 위치
def solve(index):
    global answer
    # 문자열 끝까지 도달하면 정답 출력 후 종료
    if index >= input_len:
        print(" ".join(map(str, answer)))
        exit()

    # 한 자리 숫자 시도
    target1 = int(input_str[index])
    if target1 <= n and check[target1] == 0:
        check[target1] = index + 1  # 방문 체크
        answer.append(target1)
        solve(index + 1)
        answer.pop()                 # 백트래킹
        check[target1] = 0

    # 두 자리 숫자는 문자열 끝 확인 후 시도
    if index + 1 >= input_len:
        return

    target2 = int(input_str[index:index+2])
    if target2 <= n and check[target2] == 0:
        check[target2] = index + 1
        answer.append(target2)
        solve(index + 2)
        answer.pop()
        check[target2] = 0

# DFS 시작
solve(0)
