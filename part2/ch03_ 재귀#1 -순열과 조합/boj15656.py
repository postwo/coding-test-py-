# 출력 함수: 리스트 arr를 공백으로 구분하여 한 줄로 출력
# 예시: arr = [1, 2] → 출력: "1 2"
def print_seq(arr):
    print(" ".join(map(str, arr)))  # map(str, arr)로 숫자를 문자열로 변환 후 join

# 순열 생성 재귀 함수
# arr: 선택 가능한 원소 리스트
# output: 현재 순열을 저장할 리스트
# depth: 현재 순열에서 채워진 자리 수
# n: arr 길이, m: 순열 길이
def perm(arr, output, depth, n, m):
    # 순열 완성 시 출력
    if depth == m:
        print_seq(output)  # 현재까지 만든 순열 출력
        return

    # 다음 자리 선택
    for i in range(n):        # arr의 모든 원소를 순회 (중복 허용)
        output[depth] = arr[i]  # 현재 자리(depth)에 arr[i] 배치
        perm(arr, output, depth + 1, n, m)  # 다음 자리 재귀 호출

# 입력: n = 선택 가능한 숫자 개수, m = 순열 길이
# 예시 입력: "3 2" → n=3, m=2
n, m = map(int, input().split())

# 선택 가능한 숫자 리스트 입력
# 예시 입력: "4 5 6" → numbers = [4,5,6]
numbers = list(map(int, input().split()))

# 오름차순 정렬하여 사전 순으로 순열 출력
numbers.sort()  # 예: numbers = [4,5,6]

# 순열 생성 함수 호출
# output: 길이 m의 리스트, depth=0부터 시작
perm(numbers, [0] * m, 0, n, m)
