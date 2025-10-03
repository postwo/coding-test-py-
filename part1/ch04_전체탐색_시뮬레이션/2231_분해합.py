N = int(input())
# 목표 숫자 N 입력
# 예: 입력 "216" → N = 216

def generate(seed):
    """
    seed를 이용해 새로운 수를 생성하는 함수
    생성 규칙: seed + seed의 각 자리수 합
    반환값: 생성된 수
    """
    num = seed
    # num 초기값을 seed로 설정
    # 예: seed=198 → num=198

    while seed > 0:
        num += seed % 10
        # seed의 일의 자리 수를 num에 더함
        # 예: seed=198 → num=198+8=206
        seed //= 10
        # seed를 10으로 나눠 다음 자리수로 이동
        # 예: 198 → 19 → 1 → 0

    return num
    # 최종 생성된 수 반환
    # 예: seed=198 → generate(198)=198+1+9+8=216

answer = 0
# N을 만드는 최초 생성자를 저장할 변수
# 생성자가 없으면 0으로 유지

for i in range(N + 1):
    # 0부터 N까지 모든 후보 seed 탐색
    if generate(i) == N:
        # i가 N을 만드는 생성자이면
        answer = i
        break
        # 최초 생성자이므로 반복 종료
    # 예: N=216 → generate(198)=216 → answer=198

print(answer)
# 생성자 출력
# 예: N=216 → 출력 198
# 예: N=1 → 출력 0 (생성자가 없음)
