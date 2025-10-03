# 출력용 함수: 현재 만들어진 순열(target)을 한 줄에 공백으로 구분하여 출력
# 예시: target = [1,2,3] → 출력: "1 2 3"
def print_seq(target):
    print(" ".join(map(str, target)))  # map(str, target)으로 숫자를 문자열로 변환 후 join

# 순열 생성 재귀 함수
# depth: 현재 순열에서 채워진 자리 수
# m: 순열의 길이, n: 전체 숫자 개수
# check[i]: numbers[i]가 현재 순열에 사용되었는지 여부
def perm(depth):
    # 순열이 완성되면 출력
    if depth == m:
        print_seq(output)  # 현재까지 만든 순열 출력
        return

    # 순열의 다음 자리를 선택
    for i in range(n):
        if not check[i]:  # numbers[i]가 아직 사용되지 않았다면
            check[i] = True           # 사용 표시
            output[depth] = numbers[i]  # 현재 자리(depth)에 숫자 넣기
            perm(depth + 1)            # 다음 자리 재귀 호출
            check[i] = False           # 재귀 종료 후 사용 표시 해제(백트래킹)

# 입력: n = 선택 가능한 숫자의 개수, m = 순열 길이
# 예시 입력: "3 2" → n=3, m=2
n, m = map(int, input().split())

# 입력 숫자 리스트
# 예시 입력: "4 5 6" → numbers = [4,5,6]
numbers = list(map(int, input().split()))

# 현재 만들고 있는 순열을 저장할 리스트, 길이 m
output = [0] * m

# 각 숫자가 사용되었는지 여부를 저장하는 리스트
check = [False] * n

# 숫자를 오름차순으로 정렬하여 순열 생성 시 사전 순으로 출력
numbers.sort()  # 예: numbers = [4,5,6]

# 순열 생성 함수 호출, depth=0부터 시작
perm(0)
