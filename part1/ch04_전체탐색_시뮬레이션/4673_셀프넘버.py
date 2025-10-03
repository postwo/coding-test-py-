MAX_NUMBER = 10000
# 최대 숫자 범위 설정 (1~10000)
# self number 계산 범위 지정

is_selfnum = [True] * (MAX_NUMBER + 1)
# self number 여부를 저장하는 배열
# True → 아직 자기 생성자가 없는 수
# False → 자기 생성자가 존재함
# 예: is_selfnum[5]=True → 5는 아직 자기 생성자가 없음

def generate(seed):
    num = seed
    # seed에서 생성된 수를 저장, 초기값은 seed 자신

    while seed > 0:
        num += seed % 10
        # seed의 일의 자리 숫자를 num에 더함
        # 예: seed=123 → num += 3
        seed //= 10
        # seed를 10으로 나눈 몫으로 갱신 (자릿수 한 칸 제거)
        # 예: 123 → 12 → 1 → 0

    return num
    # 최종적으로 생성된 수 반환
    # 예: seed=33 → 33+3+3=39 → return 39

for i in range(1, MAX_NUMBER + 1):
    seed = i
    # i를 시작 seed로 설정

    while True:
        num = generate(seed)
        # seed로 생성된 수 계산
        # 예: seed=33 → num=39

        if num > MAX_NUMBER:
            break
            # MAX_NUMBER를 넘으면 더 이상 표시 필요 없음

        is_selfnum[num] = False
        # num은 self number가 아님 → False로 표시
        # 예: num=39 → is_selfnum[39]=False

        seed = num
        # 다음 생성자는 현재 num으로 갱신
        # 예: seed=39 → 다음 num 계산

for i in range(1, MAX_NUMBER + 1):
    if is_selfnum[i]:
        print(i)
        # True인 값만 출력 → self number
        # 예: 출력 1,2,3,4,6,7,8,9,20,...
