import sys

# 상수 정의: LEFT=왼쪽 절반, RIGHT=오른쪽 절반
LEFT = 0
RIGHT = 1

# meet-in-the-middle DFS 함수
# index: 현재 고려 중인 숫자 인덱스
# end: 탐색 종료 인덱스
# total: 현재까지 선택된 숫자 합
def solve(index, end, total):
    global answer
    if index == end:  # 절반 범위까지 탐색 완료
        if status == LEFT:  # 왼쪽 절반일 경우
            prev = cnt.get(total, 0)  # total 합의 등장 횟수 가져오기
            cnt[total] = prev + 1     # cnt에 저장
        elif status == RIGHT:  # 오른쪽 절반일 경우
            # 오른쪽 절반에서 total을 선택했을 때 s-total이 왼쪽 절반에 있는지 확인
            answer += cnt.get(s - total, 0)
    else:
        # 현재 숫자를 선택하지 않는 경우
        solve(index + 1, end, total)
        # 현재 숫자를 선택하는 경우
        solve(index + 1, end, total + numbers[index])

# 입력: n=숫자 개수, s=목표 합
# 예시 입력: "5 0" → n=5, s=0
n, s = map(int, sys.stdin.readline().split())

# 선택 가능한 숫자 리스트
# 예시 입력: "-7 -3 -2 5 8" → numbers = [-7,-3,-2,5,8]
numbers = list(map(int, sys.stdin.readline().split()))

# 결과 카운트
answer = 0

# 왼쪽 절반 합 저장용 딕셔너리
cnt = {}

# 왼쪽 절반 DFS
status = LEFT
solve(0, n // 2, 0)

# 오른쪽 절반 DFS 및 meet-in-the-middle 계산
status = RIGHT
solve(n // 2, n, 0)

# 목표합 s=0일 때 공집합 카운트 제외
if s == 0:
    answer -= 1

# 최종 정답 출력
print(answer)
