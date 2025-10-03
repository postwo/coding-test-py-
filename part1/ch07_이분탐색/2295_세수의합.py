N = int(input())
# 입력받은 정수 개수 N
# 예: 입력 "5" → N = 5

arr = sorted([int(input()) for _ in range(N)])
# N개의 정수를 입력받아 오름차순 정렬
# 예: 입력 "2 3 5 7 12" → arr = [2,3,5,7,12]

sums = sorted([(arr[i] + arr[j]) for i in range(N) for j in range(i, N)])
# arr의 모든 두 수의 합을 계산하여 오름차순 정렬
# i<=j로 중복 포함
# 예: arr=[2,3,5] → sums=[4,5,7,6,8,10] → 정렬 → sums=[4,5,6,7,8,10]

def is_exist(A):
    # sums 배열에서 이진 탐색으로 A 존재 여부 확인
    left, right = 0, len(sums) - 1
    while left <= right:
        mid = (left + right) // 2
        if sums[mid] < A:
            left = mid + 1
        elif sums[mid] > A:
            right = mid - 1
        else:
            return 1
            # A가 sums에 존재하면 True 반환
    return 0
    # 존재하지 않으면 False 반환

flag = False
# 답을 찾으면 반복 종료용 플래그

for i in range(N - 1, 0, -1):
    # 가장 큰 수부터 검사
    for j in range(i - 1, -1, -1):
        # i보다 작은 수와 차이를 계산
        if is_exist(arr[i] - arr[j]):
            # arr[i]-arr[j]가 sums에 존재하면 arr[i]는 만들 수 있는 수
            print(arr[i])
            # 최대 수 출력
            flag = True
            break
    if flag is True:
        break
# 예: arr=[2,3,5,7,12]
# sums=[4,5,6,7,8,10,12,14,15,19]
# 12-7=5 존재 → 12 출력
