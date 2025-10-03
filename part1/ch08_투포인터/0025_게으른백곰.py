# 버킷 정보를 저장할 클래스 정의
class Bucket:
    def __init__(self, g, x):
        self.g = g  # 꿀의 양
        self.x = x  # 위치

# N: 버킷 수, K: 허용 범위
N, K = map(int, input().split())  # 예: 5 3 → N=5, K=3

# 버킷 리스트 생성
buckets = []
for _ in range(N):
    g, x = map(int, input().split())  # 각 버킷의 꿀 g와 위치 x 입력
    # 예: 4 1 → g=4, x=1
    buckets.append(Bucket(g, x))

# 위치 기준 오름차순으로 버킷 정렬
sorted_buckets = sorted(buckets, key=lambda bucket: bucket.x)
# 예: 위치 순으로 정렬 → [Bucket(x=1), Bucket(x=3), Bucket(x=5), ...]

# 슬라이딩 윈도우 초기화
next_idx = 0       # 오른쪽 포인터
max_sum = 0        # 최대 꿀 합
cur_sum = 0        # 현재 윈도우 꿀 합

# 왼쪽 포인터 기준으로 모든 버킷 순회
for i in range(N):
    # 오른쪽 포인터 이동: 위치 차이가 2*K 이하인 범위 내에서 sum 누적
    while next_idx < N and sorted_buckets[next_idx].x - sorted_buckets[i].x <= 2 * K:
        cur_sum += sorted_buckets[next_idx].g  # 현재 구간 꿀 합 증가
        next_idx += 1                           # 오른쪽 포인터 이동
    max_sum = max(max_sum, cur_sum)           # 최대값 갱신
    cur_sum -= sorted_buckets[i].g            # 왼쪽 포인터 이동 → 왼쪽 버킷 꿀 제외

# 최종 최대 꿀 합 출력
print(max_sum)
