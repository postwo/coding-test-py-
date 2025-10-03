triangle_nums = []
# 삼각수(Triangular number)를 저장할 리스트
# 삼각수: 1, 3, 6, 10, 15, ... → n*(n+1)/2

is_eureka = [0] * 1001
# 1~1000까지의 숫자가 '유레카 수'인지 여부 저장
# is_eureka[i] = 1 → i는 세 삼각수 합으로 만들 수 있음

# 1부터 삼각수 생성
for i in range(1, 1001):
    num = i * (i + 1) // 2
    # i번째 삼각수 계산
    # 예: i=3 → 3*4//2 = 6
    if num > 1000:
        break  # 1000을 넘으면 종료
    triangle_nums.append(num)
    # triangle_nums = [1, 3, 6, 10, 15, ...]

# 세 삼각수의 합으로 만들 수 있는 수 표시
for i in range(len(triangle_nums)):
    for j in range(i, len(triangle_nums)):
        for k in range(j, len(triangle_nums)):
            num = triangle_nums[i] + triangle_nums[j] + triangle_nums[k]
            # 예: triangle_nums[i]=1, j=3, k=6 → num=1+3+6=10
            if num > 1000:
                break  # 1000 초과는 무시
            is_eureka[num] = 1
            # num이 세 삼각수 합으로 만들 수 있음 표시

T = int(input())
# 테스트 케이스 개수 입력
# 예: T=3

for _ in range(T):
    K = int(input())
    # 테스트 케이스 값 입력
    # 예: K=10
    print(is_eureka[K])
    # K가 세 삼각수 합으로 만들 수 있으면 1, 아니면 0
    # 예: K=10 → 10 = 1+3+6 → 출력 1