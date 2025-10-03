# N과 K 입력 받기
N, K = map(int, input().split())
# 예: 입력 "7 3" → N=7, K=3

# Java SimpleLinkedList 역할을 하는 커스텀 Python 클래스 정의
class SimpleLinkedListNode:
    def __init__(self, item, next_node=None):
        # Node 생성: 데이터(item)와 다음 노드(next) 저장
        self.item = item
        self.next = next_node

class SimpleLinkedList:
    def __init__(self):
        # LinkedList 초기화: firstNode, lastNode, size
        self.firstNode = None
        self.lastNode = None
        self.size = 0

    def add(self, element):
        # 새 노드를 생성하고 리스트 끝에 추가
        new_node = SimpleLinkedListNode(element)
        if self.size == 0:
            # 리스트가 비어있으면 firstNode와 lastNode 모두 새 노드로
            self.firstNode = new_node
        else:
            # 마지막 노드 다음에 새 노드 연결
            self.lastNode.next = new_node
        self.lastNode = new_node
        self.size += 1
        # 예: add(1) → firstNode=1, lastNode=1, size=1

    def remove(self, idx):
        # idx 위치의 노드를 제거하고 값을 반환
        if idx < 0 or idx >= self.size:
            raise IndexError(f"Index: {idx}, Size: {self.size}")
        prev_node = None
        target_node = self.firstNode
        for _ in range(idx):
            prev_node = target_node
            target_node = target_node.next
        if prev_node is None:
            # 첫 노드 제거
            self.firstNode = self.firstNode.next
        else:
            # 이전 노드와 다음 노드 연결
            prev_node.next = target_node.next
            if prev_node.next is None:
                # 마지막 노드 제거 시 lastNode 업데이트
                self.lastNode = prev_node
        self.size -= 1
        return target_node.item
        # 예: remove(0) → 첫 노드 제거 후 item 반환

    def get_size(self):
        return self.size

# 1부터 N까지 숫자를 LinkedList에 추가
lst = SimpleLinkedList()
for i in range(1, N + 1):
    lst.add(i)
# 예: N=7 → lst: 1 → 2 → 3 → 4 → 5 → 6 → 7

# 요세푸스 순서를 저장할 리스트 초기화
ans = []
past_idx = 0  # 이전 제거한 인덱스, 처음에는 0

# N번 반복하며 리스트에서 제거
for _ in range(N):
    # 다음 제거할 인덱스 계산
    # (이전 제거 인덱스 + K - 1) % 현재 리스트 크기
    target_idx = (past_idx + K - 1) % lst.get_size()
    # idx 위치의 요소 제거 후 ans에 추가
    ans.append(lst.remove(target_idx))
    # 제거한 인덱스를 다음 계산에 사용
    past_idx = target_idx

# 최종 요세푸스 순서를 "<값1, 값2, ...>" 형식으로 출력
print("<" + ", ".join(map(str, ans)) + ">")
