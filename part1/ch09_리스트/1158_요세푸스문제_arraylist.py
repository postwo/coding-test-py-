# N과 K 입력 받기
N, K = map(int, input().split())
# 예: 입력 "7 3" → N=7, K=3

# Java SimpleArrayList 클래스 역할을 하는 커스텀 Python 클래스 정의
class SimpleArrayList:
    def __init__(self, initial_capacity=0):
        # 내부 배열 초기화, 초기 용량 설정
        self.data = [0] * initial_capacity
        self.size = 0  # 실제 데이터 개수
    def add(self, element):
        # 리스트 끝에 요소 추가
        if self.size == len(self.data):
            # 배열이 꽉 차면 capacity 증가
            self.grow_capacity()
        self.data[self.size] = element
        self.size += 1
    def grow_capacity(self):
        # capacity를 1.5배 늘림 (Java처럼)
        new_capacity = len(self.data) + (len(self.data) >> 1)
        if new_capacity == 0:  # 초기 0일 경우
            new_capacity = 1
        new_data = [0] * new_capacity
        for i in range(self.size):
            new_data[i] = self.data[i]
        self.data = new_data
    def remove(self, idx):
        # idx 위치의 요소 제거 후 반환
        if idx < 0 or idx >= self.size:
            raise IndexError(f"Index: {idx}, Size: {self.size}")
        deleted_item = self.data[idx]
        # 뒤에 있는 요소들을 한 칸씩 앞으로 이동
        for i in range(idx, self.size - 1):
            self.data[i] = self.data[i + 1]
        self.size -= 1
        return deleted_item
    def get_size(self):
        return self.size

# 1부터 N까지 숫자를 SimpleArrayList에 추가
lst = SimpleArrayList(N)
for i in range(1, N + 1):
    lst.add(i)
# 예: N=7 → lst = [1,2,3,4,5,6,7]

# 요세푸스 순서를 저장할 리스트 초기화
ans = []
past_idx = 0  # 이전 제거한 인덱스
# 예: 처음에는 아무것도 제거하지 않았으므로 past_idx=0

# N번 반복하며 리스트에서 제거
for i in range(N):
    # 다음 제거할 인덱스 계산
    # (이전 제거 인덱스 + K - 1) % 현재 리스트 크기
    target_idx = (past_idx + K - 1) % lst.get_size()
    # idx 위치의 요소 제거 후 ans에 추가
    ans.append(lst.remove(target_idx))
    # 제거한 인덱스를 다음 계산에 사용
    past_idx = target_idx

# 최종 요세푸스 순서를 "<값1, 값2, ...>" 형식으로 출력
print("<" + ", ".join(map(str, ans)) + ">")
