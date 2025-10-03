# N: 배열의 원소 개수
N = int(input())  # 입력: 6
# arr: 배열 입력
arr = list(map(int, input().split()))  # 입력: -8 -3 1 2 5 6

# 정렬: 두 포인터 접근을 위해 오름차순 정렬
arr.sort()
# 예: arr = [-8, -3, 1, 2, 5, 6]

# 두 포인터 초기화
left = 0                  # 왼쪽 포인터: 최소값 위치, arr[left]=-8
right = N - 1             # 오른쪽 포인터: 최대값 위치, arr[right]=6

# 정답 인덱스와 최소 절댓값 초기화
ans_left = left
ans_right = right
ans_abs = abs(arr[ans_left] + arr[ans_right])
# 예: arr[0]+arr[5] = -8+6=-2 → abs(-2)=2

while left < right:
    # 현재 포인터 합
    cur_sum = arr[left] + arr[right]
    # 예: -8 + 6 = -2
    # 현재 합 절댓값
    cur_abs = abs(cur_sum)
    # 예: abs(-2) = 2

    # 현재 절댓값이 최소값보다 작으면 갱신
    if ans_abs > cur_abs:
        ans_abs = cur_abs
        ans_left = left
        ans_right = right
        # 첫 반복: 2 > 2 → False, 갱신 X

    # 합이 양수이면 오른쪽 값을 줄여야 절댓값 감소 가능
    if cur_sum > 0:
        right -= 1
        # 예: cur_sum = 3 → right -= 1
    # 합이 음수이면 왼쪽 값을 늘려야 절댓값 감소 가능
    else:
        left += 1
        # 예: cur_sum = -2 → left += 1 → left=1

    # 예시 반복:
    # 1회차: left=0(-8), right=5(6) → cur_sum=-2 → left+=1 → left=1
    # 2회차: left=1(-3), right=5(6) → cur_sum=3 → cur_sum>0 → right-=1 → right=4
    # 3회차: left=1(-3), right=4(5) → cur_sum=2 → cur_sum>0 → right-=1 → right=3
    # 4회차: left=1(-3), right=3(2) → cur_sum=-1 → cur_abs=1 → ans_abs 갱신 → ans_left=1, ans_right=3
    # 5회차: left=2(1), right=3(2) → cur_sum=3 → right-=1 → right=2 → while 종료

# 최종 결과 출력: 합이 0에 가장 가까운 두 수
print(arr[ans_left], arr[ans_right])
# 출력: -3 2
