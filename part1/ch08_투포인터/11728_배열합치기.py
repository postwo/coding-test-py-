# 두 정렬된 리스트를 합쳐서 오름차순으로 출력하는 병합 정렬 방식 예제

# N: 첫 번째 리스트 길이, M: 두 번째 리스트 길이
N, M = map(int, input().split())
# 예: 3 4 → N=3, M=4

# 첫 번째 리스트 입력, 마지막에 큰 수(무한대) 추가 → 경계 처리용
li1 = list(map(int, input().split())) + [1000000001]
# 예: 1 3 5 → li1 = [1,3,5,1000000001]

# 두 번째 리스트 입력, 마지막에 큰 수(무한대) 추가 → 경계 처리용
li2 = list(map(int, input().split())) + [1000000001]
# 예: 2 4 6 8 → li2 = [2,4,6,8,1000000001]

# 두 리스트를 병합하면서 인덱스 추적
index1 = index2 = 0  # li1, li2의 현재 비교 위치

# li1 또는 li2 어느 한쪽이 끝날 때까지 반복
while index1 < N or index2 < M:
    # li1 현재 값이 li2 현재 값보다 작으면 li1 출력
    if li1[index1] < li2[index2]:
        print(li1[index1], end=' ')  # 예: 1
        index1 += 1                  # li1 인덱스 이동
    else:
        # 그렇지 않으면 li2 출력
        print(li2[index2], end=' ')  # 예: 2
        index2 += 1                  # li2 인덱스 이동
print()  # 마지막에 줄 바꿈
