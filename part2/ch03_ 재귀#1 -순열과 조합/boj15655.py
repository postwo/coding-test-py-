# 출력 함수: 리스트 arr를 공백으로 구분하여 한 줄로 출력
# 예시: arr = [1,2] → 출력: "1 2"
def print_seq(arr):
    print(" ".join(map(str, arr)))  # map(str, arr)로 숫자를 문자열로 변환 후 join

# 조합 생성 재귀 함수
# arr: 선택할 원소 리스트
# output: 현재 선택된 조합을 저장
# check: arr[i] 사용 여부
# depth: 현재 조합에서 채워진 자리 수
# n: arr 길이, m: 조합 길이
# start: 다음 선택할 인덱스 시작점 (중복 방지)
def perm(arr, output, check, depth, n, m, start):
    # 조합 완성 시 출력
    if depth == m:
        print_seq(output)  # 현재까지 만든 조합 출력
        return

    # 다음 자리 선택
    for i in range(start, n):  # start부터 n-1까지 반복하여 중복 방지
        if not check[i]:       # 아직 사용되지 않은 원소라면
            check[i] = True          # 사용 표시
            output[depth] = arr[i]   # 현재 자리(depth)에 arr[i] 배치
            perm(arr, output, check, depth + 1, n, m, i + 1)  # 다음 자리 재귀
            check[i] = False         # 재귀 종료 후 백트래킹: 사용 해제

# 입력: n = 원소 수, m = 조합 길이
# 예시 입력: "4 2" → n=4, m=2
n, m = map(int, input().split())

# 선택할 숫자 리스트 입력
# 예시 입력: "9 8 7 1" → numbers = [9,8,7,1]
numbers = list(map(int, input().split()))

# 숫자를 오름차순으로 정렬하여 사전 순 조합 생성
numbers.sort()  # 예: numbers = [1,7,8,9]

# 조합 생성 함수 호출
# output: 길이 m의 리스트, check: 길이 n의 False 리스트, depth=0, start=0
perm(numbers, [0] * m, [False] * n, 0, n, m, 0)
