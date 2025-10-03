N, M = map(int, input().split())
# N: 강의 수, M: 블루레이 개수
# 예: 입력 "9 3" → N=9, M=3

lectures = list(map(int, input().split()))
# 각 강의 길이 입력
# 예: 입력 "1 2 3 4 5 6 7 8 9" → lectures=[1,2,3,4,5,6,7,8,9]

l, r = max(lectures), sum(lectures)
# 블루레이 최소 크기 = 가장 긴 강의, 최대 크기 = 전체 강의 합
# 예: lectures=[1,2,3,4,5,6,7,8,9] → l=9, r=45

while l < r:
    m = (l + r) // 2
    # 현재 블루레이 크기 후보 m 설정 (중간값)
    lecture_num, current_length = 1, 0
    # lecture_num: 필요한 블루레이 개수 초기화 1
    # current_length: 현재 블루레이에 담긴 강의 길이 합 초기화 0

    for lecture in lectures:
        current_length += lecture
        # 현재 블루레이에 강의 추가
        if current_length > m:
            # 블루레이 용량 초과 시 새 블루레이로 넘어감
            lecture_num += 1
            current_length = lecture
            # 현재 강의 길이를 새로운 블루레이에 추가
    if lecture_num > M:
        # 필요한 블루레이 수가 많으면 용량을 늘려야 함
        l = m + 1
    else:
        # 필요한 블루레이 수가 M 이하이면 용량 줄여도 됨
        r = m

print(l)
# 최소 블루레이 크기 출력
# 예: lectures=[1,2,3,4,5,6,7,8,9], M=3 → 출력 17
# 이유: 블루레이 17크기로 나누면 [1~5]=15,[6~8]=21,[9]=9 → 실제 최적 분배는 [1~6]=21,[7~8]=15,[9]=9 → 최소 17 가능
