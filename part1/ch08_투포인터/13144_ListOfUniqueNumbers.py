# N: 배열 길이 입력
N = int(input())
# 예: 5

# 배열 입력
arr = list(map(int, input().split()))
# 예: [1, 2, 1, 3, 2]

# appeared[i] : 숫자 i가 현재 윈도우에 등장했는지 체크
appeared = [False] * 100001
# 1 ≤ arr[i] ≤ 100000 이므로 충분히 큰 배열 생성

ans_cnt = 0  # 모든 부분 배열의 개수 합
next_idx = 0  # 슬라이딩 윈도우의 오른쪽 끝 인덱스

# i: 슬라이딩 윈도우의 왼쪽 시작점
for i in range(N):
    # next_idx를 가능한 한 오른쪽으로 이동시키며 중복 없는 최대 부분 배열 유지
    while next_idx < N:
        if appeared[arr[next_idx]]:  # 이미 등장한 숫자이면 멈춤
            break
        appeared[arr[next_idx]] = True  # 등장 표시
        next_idx += 1  # 오른쪽 확장
    # i에서 시작하는 중복 없는 부분 배열 개수: next_idx - i
    ans_cnt += next_idx - i
    # 왼쪽 숫자를 제거하여 다음 윈도우를 준비
    appeared[arr[i]] = False

# 결과 출력: 중복 없는 부분 배열 총 개수
print(ans_cnt)
