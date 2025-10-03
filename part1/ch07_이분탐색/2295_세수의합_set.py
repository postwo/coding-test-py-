N = int(input())
# 입력받을 정수의 개수 N
# 예: 입력 "5" → N = 5

arr = sorted([int(input()) for _ in range(N)])
# N개의 정수를 입력받아 오름차순으로 정렬
# 예: 입력 "2 3 5 7 12" → arr = [2,3,5,7,12]

sums = set()
# 두 수의 합을 저장할 set 생성, 중복 제거용
# 예: arr=[2,3,5] → sums에 2+2=4, 2+3=5, 2+5=7, 3+3=6, 3+5=8, 5+5=10 저장 → sums={4,5,6,7,8,10}

for i in range(N):
    for j in range(i, N):
        sums.add(arr[i] + arr[j])
        # arr[i]와 arr[j] 합을 sums에 추가
        # i<=j → 자기 자신과 합도 포함
        # 예: i=0,j=1 → 2+3=5 → sums={4,5}

flag = False
# 답을 찾으면 반복 종료용 플래그

for i in range(N - 1, 0, -1):
    # 가장 큰 수부터 검사 (최댓값을 먼저 찾기 위해)
    for j in range(i - 1, -1, -1):
        # i보다 작은 수와 차이를 계산
        if arr[i] - arr[j] in sums:
            # 차이가 sums에 존재하면 arr[i]는 다른 두 수 합으로 만들 수 있음
            print(arr[i])
            # 최대 수 출력
            flag = True
            break
    if flag is True:
        break
# 예: arr=[2,3,5,7,12], sums={4,5,6,7,8,10,12,14,15,19}
# i=4(arr[i]=12), j=3(arr[j]=7) → 12-7=5 ∈ sums → 12 출력
