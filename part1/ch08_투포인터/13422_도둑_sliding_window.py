# 테스트 케이스 수 입력
for _ in range(int(input())):
    # N: 원형 배열 크기, M: 연속 선택 개수, K: 최소 합
    N, M, K = map(int, input().split())
    # 각 집의 금액 리스트 입력
    money = list(map(int, input().split()))
    # 예: money = [1,2,3,4,5]

    # 처음 M개 집의 합 계산 (슬라이딩 윈도우 시작)
    current_sum = sum(money[:M])
    # 예: money[:M] = [1,2,3], current_sum=6

    # 초기 ans: 처음 구간이 최소 합 K를 만족하지 못하면 1, 아니면 0
    ans = 1 if current_sum < K else 0

    # N != M인 경우에만 원형 배열 슬라이딩 진행
    if N != M:
        # i번째 집부터 시작하는 구간 검사, 슬라이딩 윈도우
        for i in range(1, N):
            # 이전 시작점 금액 제외
            current_sum -= money[i - 1]
            # 새 끝점 금액 추가, 원형 배열 처리: (i + M - 1) % N
            current_sum += money[(i + M - 1) % N]
            # 구간 합이 K보다 작으면 ans 증가
            if current_sum < K:
                ans += 1
            # 예: N=5, M=3 → i=1: sum=6-1+4=9 < K → ans+=1
            # i=2: sum=9-2+5=12 ≥ K → ans unchanged

    # 결과 출력
    print(ans)
