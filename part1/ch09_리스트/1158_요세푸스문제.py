# N과 K 입력 받기
N, K = map(int, input().split())
# 예: 입력 "7 3" → N=7, K=3

# 1부터 N까지 숫자를 담은 리스트 생성
lst = list(range(1, N + 1))
# 예: N=7 → lst = [1, 2, 3, 4, 5, 6, 7]

# 요세푸스 순서를 저장할 리스트 초기화
ans = []
# 이전 제거한 인덱스를 저장할 변수 초기화
past_idx = 0
# 예: 처음에는 아무것도 제거하지 않았으므로 past_idx = 0

# N번 반복하며 리스트에서 제거
for i in range(N):
    # 다음 제거할 인덱스를 계산
    # (이전 제거 인덱스 + K - 1) % 현재 리스트 길이
    # 예: K=3, past_idx=0, len(lst)=7 → target_idx = (0+3-1)%7 = 2
    target_idx = (past_idx + K - 1) % len(lst)

    # 리스트에서 target_idx 위치 요소 제거 후 ans에 추가
    # 예: lst.pop(2) → 제거된 값 = 3, lst = [1,2,4,5,6,7], ans = [3]
    ans.append(lst.pop(target_idx))

    # 제거한 인덱스를 다음 계산에 사용
    past_idx = target_idx
    # 예: past_idx = 2

# 최종 요세푸스 순서를 문자열로 변환하여 출력
# "<값1, 값2, 값3, ...>" 형식으로 출력
# 예: ans = [3,6,2,7,5,1,4] → 출력 = "<3, 6, 2, 7, 5, 1, 4>"
print("<" + ", ".join(map(str, ans)) + ">")

