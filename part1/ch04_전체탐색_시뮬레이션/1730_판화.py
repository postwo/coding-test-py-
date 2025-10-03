N = int(input())
# 격자 크기 입력
# N x N 격자 생성
# 예: 입력 "5" → 5x5 격자

command = input()
# 이동 명령 입력 (U,D,L,R)
# 예: 입력 "RRDDLU"

# 세로/가로 통과 표시 배열 초기화
pass_vertical = [[0 for _ in range(N)] for _ in range(N)]
# 세로 이동 여부 저장
pass_horizontal = [[0 for _ in range(N)] for _ in range(N)]
# 가로 이동 여부 저장

x, y = 0, 0
# 현재 위치 (0,0)에서 시작

for i in command:
    # 명령 순서대로 처리
    if i == 'U':
        if y > 0:
            pass_horizontal[y][x] = True
            # 현재 칸에서 위로 이동 표시
            y -= 1
            pass_horizontal[y][x] = True
            # 이동한 칸에서도 통과 표시
    elif i == 'D':
        if y < N - 1:
            pass_horizontal[y][x] = True
            y += 1
            pass_horizontal[y][x] = True
    elif i == 'L':
        if x > 0:
            pass_vertical[y][x] = True
            x -= 1
            pass_vertical[y][x] = True
    elif i == 'R':
        if x < N - 1:
            pass_vertical[y][x] = True
            x += 1
            pass_vertical[y][x] = True

for i in range(N):
    for j in range(N):
        # 세로/가로 이동 여부에 따라 출력 문자 결정
        if not pass_vertical[i][j] and not pass_horizontal[i][j]:
            print(".", end="")
            # 이동 없음 → '.'
        elif not pass_vertical[i][j] and pass_horizontal[i][j]:
            print("|", end="")
            # 가로 이동만 → '|'
        elif pass_vertical[i][j] and not pass_horizontal[i][j]:
            print("-", end="")
            # 세로 이동만 → '-'
        else:
            print("+", end="")
            # 둘 다 이동 → '+'
    print("")
    # 한 행 출력 후 줄바꿈