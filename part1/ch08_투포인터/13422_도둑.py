# 원형 배열에서 연속 구간 합 계산 함수
# acc: 누적합 배열, l: 구간 시작, r: 구간 끝
def get_range_sum(acc, l, r):
    # l <= r: 구간이 배열 안에서 연속적일 때
    if l <= r:
        # acc[r] - acc[l-1]: prefix sum 공식
        # 예: acc = [0, 1, 3, 6, 10], l=2, r=3 → sum = acc[3]-acc[1]=6-1=5
        return acc[r] - acc[l - 1]
    # l > r: 구간이 배열을 넘어 원형으로 돌아갈 때
    # 예: N=5, l=4, r=2 → sum = sum[4..5] + sum[1..2] = (acc[5]-acc[3]) + (acc[2]-acc[0])
    return acc[len(acc) - 1] - acc[l - 1] + acc[r]

# 테스트 케이스 개수 입력
for _ in range(int(input())):
    # N: 구간 길이, M: 연속 선택 개수, K: 최소 합
    N, M, K = map(int, input().split())
    # money[i]: i번째 집의 금액, 1-based index로 편하게 계산하기 위해 0 추가
    money = [0] + list(map(int, input().split()))
    # 누적합 배열 생성
    acc_money = [0] * (N + 1)
    for i in range(1, N + 1):
        acc_money[i] = acc_money[i - 1] + money[i]
        # 예: money=[0,1,2,3], acc_money=[0,1,3,6]

    ans = 0  # 조건을 만족하지 못하는 시작점 개수
    # i번째 집부터 M개를 연속 선택
    for i in range(1, N + 1):
        # (i + M - 2) % N + 1: 원형 배열 처리
        # 예: N=5, M=3, i=4 → end = (4+3-2)%5+1 = 5
        if get_range_sum(acc_money, i, (i + M - 2) % N + 1) < K:
            ans += 1  # 최소 합 K를 만족하지 못하면 ans 증가
    # N == M인 경우, 모든 원소를 선택하면 조건 충족 여부가 1개로 고정
    if N == M:
        ans = min(1, ans)
    # 결과 출력
    print(ans)
