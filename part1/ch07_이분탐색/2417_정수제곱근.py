def calc_sqrt_integer(N):
    # N의 정수 제곱근을 계산하는 함수
    # 입력: N (0 이상 정수)
    # 출력: N의 정수 제곱근 (제곱 <= N 인 가장 큰 정수)

    l, r = 0, 1 << 32
    # 이분 탐색 범위 설정
    # l: 최소 후보 0
    # r: 최대 후보 2^32 (32비트 충분히 큰 값)
    # 예: N=10 → l=0, r=4294967296

    while l <= r:
        mid = (l + r) // 2
        # 중간값 계산
        # 예: l=0, r=4294967296 → mid=2147483648

        if mid * mid == N:
            # 제곱이 N과 정확히 같으면 mid 반환
            # 예: N=16, mid=4 → mid*mid=16 → return 4
            return mid

        if mid * mid < N:
            # mid^2 < N → 더 큰 값 필요
            l = mid + 1
        else:
            # mid^2 > N → 더 작은 값 필요
            r = mid - 1

    return r + 1
    # 반복문 종료 후 r+1 반환
    # r^2 <= N < (r+1)^2인 경우 r+1을 반환하여 올림 처리
    # 예: N=10 → 정수 제곱근은 3 → r=3 → r+1=4

print(calc_sqrt_integer(int(input())))
# 사용자 입력 N 받고 함수 호출
# 예: 입력 10 → 출력 4
# 예: 입력 16 → 출력 4
