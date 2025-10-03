N, K = map(int, input().split())
# N: 자리 수, K: 입력 정보 개수
# map(int, ...) → 문자열을 정수로 변환
# 예: 입력 "5 3" → N=5, K=3

cur_idx = 0
# 현재 기준 위치 저장, 초기에는 0번째 자리
# 예: cur_idx=0

ans = ['?' for i in range(N)]
# 각 자리의 결과를 저장, 초기에는 '?'로 표시
# 예: N=5 → ans=['?', '?', '?', '?', '?']

check = [0 for i in range(26)]
# 알파벳 사용 여부 확인용 배열 (A~Z) 초기화, 실제 코드에서는 사용 안 함

for i in range(K):
    S, C = input().split()
    S = int(S)
    # S: 이동 거리, C: 알파벳 문자
    # 예: 입력 "2 B" → S=2, C='B'

    next_idx = ((cur_idx - S) % N + N) % N
    # 현재 위치에서 왼쪽으로 S칸 이동 후 원형 배열 인덱스 계산
    # % N → 음수 인덱스 방지
    # 예: cur_idx=0, S=2, N=5 → next_idx=3

    if ans[next_idx] != '?' and ans[next_idx] != C:
        print("!")
        break
        # 이동한 위치에 이미 다른 문자가 있으면 모순 발생, "!" 출력 후 종료
        # 예: ans[3]='B'인데 새 입력 C='C' → 모순

    elif ans[next_idx] == '?' and C in ans:
        print("!")
        break
        # 아직 빈 자리지만 C가 다른 위치에 이미 존재하면 모순 발생, "!" 출력 후 종료
        # 예: ans=['C','?','?','B','?'], 새 입력 C='B' → 모순

    ans[next_idx] = C
    # 이동한 위치에 문자를 기록
    # 예: next_idx=3, C='B' → ans=['?', '?', '?', 'B', '?']

    cur_idx = next_idx
    # 현재 위치를 이동 후 위치로 업데이트

    if i == K - 1:
        ans = ans[cur_idx:] + ans[:cur_idx]
        # 마지막 입력 처리 후 결과를 현재 위치 기준으로 순회 배열 회전
        # 예: cur_idx=4, ans=['?','C','?','?','B'] → ans=['B','?','C','?','?']

        print("".join(ans))
        # 리스트를 문자열로 합쳐서 출력
        # 예: 출력 "B?C??"
