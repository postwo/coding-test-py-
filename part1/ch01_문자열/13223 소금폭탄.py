current = input().split(":")
# input() : 사용자로부터 문자열 입력받음
# split(":") : 문자열을 ':' 기준으로 잘라서 리스트로 반환
# 예: 입력 "12:34:56" → ["12", "34", "56"]
# split() = 문자열을 구분자(sep)를 기준으로 잘라서 리스트(list)로 반환


target = input().split(":")
# 목표 시각 입력받고 ':' 단위로 잘라 리스트로 저장
# 예: 입력 "14:20:10" → ["14", "20", "10"]


current_h, current_m, current_s = map(int, current)
# map(int, current) : 리스트의 모든 원소를 정수(int)로 변환
# 예: ["12","34","56"] → [12, 34, 56]
# 이후 언패킹(unpacking)으로 시, 분, 초 각각 변수에 저장
# current_h = 12, current_m = 34, current_s = 56


target_h, target_m, target_s = map(int, target)
# 목표 시각도 똑같이 정수 변환 및 언패킹
# 예: ["14","20","10"] → [14, 20, 10]


current_sec = current_h * 3600 + current_m * 60 + current_s
# 현재 시간을 '초 단위'로 환산
# 시*3600 + 분*60 + 초
# 예: 12:34:56 → 12*3600 + 34*60 + 56 = 45296초


target_sec = target_h * 3600 + target_m * 60 + target_s
# 목표 시간도 초 단위로 변환
# 예: 14:20:10 → 51610초


need_sec = target_sec - current_sec
# 목표 시간까지 남은 시간을 '초 단위'로 계산
# 예: 51610 - 45296 = 6314초


if need_sec <= 0:
    need_sec += 24 * 3600
# 만약 목표 시간이 현재 시간보다 같거나 이전이라면
# (즉, 하루가 넘어가는 경우) → 24시간(86400초)을 더해줌
# 예: current=23:50:00, target=00:10:00 이면
# target_sec(600) - current_sec(85800) = -85200 → 음수
# 따라서 need_sec = -85200 + 86400 = 1200초 (20분)


need_h = need_sec // 3600
# 몫 연산(//) : 전체 시간(초)에서 몇 시간이 남았는지 계산
# 예: 6314초 // 3600 = 1시간


need_m = (need_sec % 3600) // 60
# 나머지(%)를 이용해 시간 빼고 남은 분 계산
# 예: 6314 % 3600 = 2714 → 2714초 // 60 = 45분


need_s = need_sec % 60
# 분까지 빼고 나머지 초 계산
# 예: 2714 % 60 = 14초


print("{:02d}:{:02d}:{:02d}".format(need_h, need_m, need_s))
# format() : 문자열 포매팅
# {:02d} → 정수를 최소 2자리로 출력, 빈 자리는 0으로 채움
# 예: 1시간 5분 9초 → "01:05:09"