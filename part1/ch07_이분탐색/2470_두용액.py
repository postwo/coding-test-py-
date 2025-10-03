N = int(input())
# N: 입력된 정수 리스트의 길이
# 예: 입력 "5" → N=5

li = sorted(list(map(int, input().split())))
# 정수 리스트 입력 후 정렬
# 예: 입력 "1 60 -10 70 -80" → li=[-80, -10, 1, 60, 70]

def find_nearest_value(left, right, value):
    # li[left:right+1] 구간에서 value와 가장 가까운 값 찾기
    # 입력: left, right (검색 범위), value (찾으려는 기준 값)
    nearest_value = li[left]
    nearest_diff = abs(value - nearest_value)
    l, r = left + 1, right

    while l <= r:
        mid = (l + r) // 2
        # 중간값 인덱스 계산
        diff = abs(value - li[mid])
        # 현재 값과 기준 값 차이 계산
        if diff < nearest_diff:
            # 더 작은 차이가 있으면 갱신
            nearest_value = li[mid]
            nearest_diff = diff
        if li[mid] < value:
            # 중간값이 기준값보다 작으면 오른쪽 탐색
            l = mid + 1
        elif li[mid] > value:
            # 중간값이 기준값보다 크면 왼쪽 탐색
            r = mid - 1
        else:
            # 정확히 일치하는 값 발견 → 바로 반환
            return value
    return nearest_value
    # 탐색 종료 후 가장 가까운 값 반환
    # 예: li=[-10, 1, 5], value=3 → nearest_value=1

ans_abs = abs(li[0] + li[1])
ans1, ans2 = li[0], li[1]
# 초기값 설정: 첫 두 원소의 합
# 예: li=[-80, -10, 1, 60, 70] → ans_abs=70, ans1=-80, ans2=-10

for i in range(0, N - 1):
    # 리스트 순회하면서 i번째 값 기준으로 가장 합이 0에 가까운 쌍 탐색
    pair_value = find_nearest_value(i + 1, N - 1, -li[i])
    # 현재 값의 음수에 가장 가까운 값을 검색
    sum_abs = abs(li[i] + pair_value)
    # 두 값 합의 절댓값 계산
    if ans_abs > sum_abs:
        # 기존 최소 절댓값보다 작으면 갱신
        ans_abs = sum_abs
        ans1, ans2 = li[i], pair_value
    # 예: li[i]=-80 → 기준값 80과 가까운 값=70 → sum_abs=10 → 갱신됨

print(ans1, ans2)
# 결과 출력
# 예: li=[-80, -10, 1, 60, 70] → 출력: -80 70
# 가장 합이 0에 가까운 두 용액의 값
