from itertools import combinations
# itertools 라이브러리의 combinations 함수 임포트
# combinations(iterable, r) → iterable에서 r개를 뽑는 모든 조합 생성
# 예: [1,2,3]에서 2개 뽑기 → (1,2), (1,3), (2,3)

dwarf = []
# 난쟁이 키를 저장할 리스트

for i in range(9):
    dwarf.append(int(input()))
    # 9명의 난쟁이 키 입력
    # 예: 20, 7, 23, 19, 10, 15, 25, 8, 13

    for com in combinations(dwarf, 7):
    # 9명 중 7명을 뽑는 모든 조합 탐색
    # 예: (20,7,23,19,10,15,25), (20,7,23,19,10,15,8), ...

        if sum(com) == 100:
        # 뽑은 7명의 키 합이 100이면
        # 조건 만족 → 정답 후보

            for i in sorted(com):
                print(i)
                # 키 오름차순 출력
                # 예: (7,10,13,19,20,23,8) → 7,8,10,13,19,20,23

                break
                # 조건 만족 후 첫 번째 조합만 출력하고 종료
                # 중복된 조합이나 다른 순서는 필요 없음
