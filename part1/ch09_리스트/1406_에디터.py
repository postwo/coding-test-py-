# 문자열 입력과 명령어 수 입력
origin = input().rstrip()  # 예: "abc" → origin = "abc"
M = int(input())           # 예: 3 → 명령어 3개 입력

# 커서 위치를 기준으로 좌측과 우측 스택 생성
# 좌측 스택: 커서 왼쪽 문자열, 우측 스택: 커서 오른쪽 문자열
left_stack = list(origin)  # 예: ['a', 'b', 'c']
right_stack = []           # 초기에는 커서가 맨 뒤 → 오른쪽 스택 비어 있음

# M개의 명령 처리
for _ in range(M):
    cmd_line = input().split()  # 명령과 문자(옵션) 입력
    cmd = cmd_line[0]           # 명령어만 추출, 예: 'L', 'D', 'B', 'P'

    if cmd == 'L':
        # 커서를 왼쪽으로 이동 → 왼쪽 스택에서 pop해서 오른쪽 스택으로 push
        if left_stack:           # 왼쪽 스택이 비어있지 않으면
            right_stack.append(left_stack.pop())
        # 예: left=['a','b'], right=['c'] → 커서 한 칸 왼쪽 이동

    elif cmd == 'D':
        # 커서를 오른쪽으로 이동 → 오른쪽 스택에서 pop해서 왼쪽 스택으로 push
        if right_stack:
            left_stack.append(right_stack.pop())
        # 예: left=['a'], right=['b','c'] → 커서 한 칸 오른쪽 이동

    elif cmd == 'B':
        # 커서 왼쪽 문자 삭제 → 왼쪽 스택에서 pop
        if left_stack:
            left_stack.pop()
        # 예: left=['a','b'] → pop() → left=['a']

    elif cmd == 'P':
        # 커서 왼쪽에 문자 추가 → 왼쪽 스택에 push
        left_stack.append(cmd_line[1])
        # 예: cmd_line = ['P','x'] → left=['a','b','x']

# 최종 문자열 출력: 왼쪽 스택 + 오른쪽 스택(역순)
# 오른쪽 스택은 스택 구조이므로 reversed()로 뒤집어서 합침
result = ''.join(left_stack + right_stack[::-1])
print(result)
