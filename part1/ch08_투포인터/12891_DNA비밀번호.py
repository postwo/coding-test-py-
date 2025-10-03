# DNA 비밀번호 문제 예제
# S: 문자열 길이, P: 부분 문자열 길이
S, P = map(int, input().split())
# 예: 9 8 → S=9, P=8

# DNA 문자열 입력
sequence = input()
# 예: "CCTGGATTG"

# 최소 각 DNA 염기 수 입력 [A, C, G, T]
minimum_base_count = list(map(int, input().split()))
# 예: 2 0 1 1 → 최소 A:2, C:0, G:1, T:1

# DNA 염기와 인덱스 매핑
dic = {'A': 0, 'C': 1, 'G': 2, 'T': 3}

# 현재 슬라이딩 윈도우 안의 각 염기 수
current_base_count = [0] * 4

# 초기 P길이 부분 문자열의 염기 수 계산
for ch in sequence[:P]:
    current_base_count[dic[ch]] += 1
# 예: 처음 8개 "CCTGGATT" → current_base_count = [2,2,2,2]

# 현재 부분 문자열이 조건을 만족하는지 확인하는 함수
def is_valid_sequence():
    # 모든 염기가 최소 요구 수 이상인지 확인
    for i in range(4):
        if current_base_count[i] < minimum_base_count[i]:
            return 0  # 최소 요구 수 미달
    return 1  # 조건 만족

# 초기 부분 문자열 체크
ans = is_valid_sequence()
# 예: 조건 만족 → ans = 1

# 슬라이딩 윈도우로 문자열 끝까지 이동
for i in range(1, S - P + 1):
    # 이전 위치의 왼쪽 문자 제거
    current_base_count[dic[sequence[i - 1]]] -= 1
    # 새로 포함된 오른쪽 문자 추가
    current_base_count[dic[sequence[i + P - 1]]] += 1
    # 현재 윈도우 체크 후 ans에 합산
    ans += is_valid_sequence()

# 결과 출력: 조건 만족 부분 문자열 개수
print(ans)
