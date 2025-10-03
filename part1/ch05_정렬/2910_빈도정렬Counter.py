from collections import Counter
# Counter: 리스트나 문자열에서 요소별 개수 세기 → 딕셔너리 형태 반환

N, C = map(int, input().split())
# N: 숫자 개수, C: 최대 숫자 범위 (사용하지는 않음)
# 예: 입력 "5 3" → N=5, C=3

arr = list(map(int, input().split()))
# 숫자 입력 → 리스트 변환
# map(int, ...) → 문자열 입력을 정수로 변환
# 예: 입력 "2 1 2 2 3" → arr = [2,1,2,2,3]

frequencies = Counter(arr)
# arr의 각 숫자별 등장 횟수 계산
# Counter({2:3,1:1,3:1})

sorted_nums = sorted(arr, key=lambda num: (-frequencies[num], arr.index(num)))
# 정렬:
# 1. -frequencies[num] → 등장 횟수 내림차순
# 2. arr.index(num) → 등장 횟수가 같으면 처음 등장한 순서 기준
# 예: arr=[2,1,2,2,3] → frequencies={2:3,1:1,3:1}
# 정렬 결과: [2,2,2,1,3]

print(*sorted_nums)
# * → 리스트 언팩하여 공백으로 구분된 출력
# 출력 예: "2 2 2 1 3"
