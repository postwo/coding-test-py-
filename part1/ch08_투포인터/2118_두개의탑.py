# N: 나무나 돌과 같이 링 형태로 배치된 점들의 개수
N = int(input())
# distance: 각 점 사이의 거리 리스트
distance = [int(input()) for _ in range(N)]
# distance_sum: 전체 거리를 합산
distance_sum = sum(distance)
# 예: N=5, distance=[2, 3, 1, 4, 2] → distance_sum=12

pair_index = 1  # 오른쪽 포인터 시작
left_distance = distance[0]  # 왼쪽 구간 합
right_distance = distance_sum - distance[0]  # 오른쪽 구간 합
max_distance = min(left_distance, right_distance)  # 최대 최소 거리 초기값

# i: 왼쪽 시작점 인덱스
for i in range(N):
    # 오른쪽 거리가 왼쪽보다 길다면 오른쪽 포인터 이동
    while left_distance < right_distance:
        left_distance += distance[pair_index]  # 왼쪽에 거리 추가
        right_distance -= distance[pair_index]  # 오른쪽에서 거리 차감
        pair_index = (pair_index + 1) % N  # 링 형태이므로 모듈로 연산

    # 현재 구간에서 최소거리의 최대값 갱신
    max_distance = max(max_distance, min(left_distance, right_distance))
    # 왼쪽 시작점을 오른쪽으로 이동시키며 구간 재조정
    left_distance -= distance[i]
    right_distance += distance[i]

# 결과 출력: 왼쪽/오른쪽 구간 중 최소값의 최대값
print(max_distance)
