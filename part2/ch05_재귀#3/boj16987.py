import sys

# 계란 클래스 정의
class Egg:
    def __init__(self, durability, weight):
        self.durability = durability  # 내구도
        self.weight = weight          # 무게

    # 다른 계란과 충돌(fight) 시 내구도 감소
    def fight(self, other):
        self.durability -= other.weight
        other.durability -= self.weight

    # fight 후 복구(백트래킹)
    def restore(self, other):
        self.durability += other.weight
        other.durability += self.weight

# DFS + 백트래킹으로 최대 깨진 계란 수 계산
# pick: 현재 집을 계란 인덱스
def solve(pick):
    global answer
    if pick == n:  # 모든 계란 시도 완료
        # 깨진 계란 수 계산
        count = sum(1 for egg in eggs if egg.durability <= 0)
        answer = max(answer, count)  # 최대값 갱신
        return

    # 현재 계란 내구도가 남아있으면
    if eggs[pick].durability > 0:
        target_exists = False
        for target in range(n):
            if target == pick:  # 자기 자신은 건너뜀
                continue
            if eggs[target].durability > 0:  # 깨지지 않은 계란
                target_exists = True
                eggs[pick].fight(eggs[target])  # 충돌
                solve(pick + 1)                # 다음 계란으로 DFS
                eggs[pick].restore(eggs[target])  # 백트래킹
        # 맞힐 계란이 없으면 그냥 다음 계란으로 이동
        if not target_exists:
            solve(pick + 1)
    else:
        # 현재 계란이 깨졌으면 다음 계란으로 이동
        solve(pick + 1)

# 입력: n=계란 수
# 예시 입력: "3"
n = int(sys.stdin.readline())

# 계란 정보 입력: 내구도, 무게
# 예시 입력:
# 8 5
# 1 100
# 3 5
eggs = []
for _ in range(n):
    durability, weight = map(int, sys.stdin.readline().split())
    eggs.append(Egg(durability, weight))

# 결과 저장 변수
answer = 0

# DFS 호출 시작: 첫 번째 계란부터
solve(0)

# 최대 깨진 계란 수 출력
print(answer)
