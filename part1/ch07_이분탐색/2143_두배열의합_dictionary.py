T = int(input())
# 목표 합 T 입력
# 예: 입력 "5" → T = 5

N = int(input())
li1 = list(map(int, input().split()))
# 첫 번째 수열 길이 N, 요소 입력
# 예: 입력 "1 3 1 2" → li1 = [1, 3, 1, 2]

M = int(input())
li2 = list(map(int, input().split()))
# 두 번째 수열 길이 M, 요소 입력
# 예: 입력 "1 3 2" → li2 = [1, 3, 2]

dic = {}
# li1의 모든 연속 부분합을 key로, 등장 횟수를 value로 저장
for i in range(N):
    cur = 0
    for j in range(i, N):
        cur += li1[j]
        # i번째부터 j번째까지 연속합 계산
        if cur in dic.keys():
            dic[cur] += 1
            # 이미 존재하면 횟수 증가
        else:
            dic[cur] = 1
            # 새로 발견한 합이면 1로 초기화
# 예: li1=[1,3,1,2] → 부분합 1,4,5,7,3,4,6,1,3,2
# dic={1:2, 3:2, 4:2, 5:1, 6:1, 7:1}

ans = 0
# 합이 T가 되는 경우의 수 카운트
for i in range(M):
    cur = 0
    for j in range(i, M):
        cur += li2[j]
        # li2에서 i~j 연속 부분합 계산
        if T - cur in dic.keys():
            # li1에서 필요한 합 존재 여부 확인
            ans += dic[T - cur]
            # 존재하면 등장 횟수만큼 ans 증가
# 예: li2=[1,3,2], T=5 → li2 부분합: 1,4,2,5,3
# li1에서 (5-1)=4, (5-4)=1 등 필요한 합을 dic에서 찾아 카운트

print(ans)
# 최종 답안 출력
# 예: 출력 7
