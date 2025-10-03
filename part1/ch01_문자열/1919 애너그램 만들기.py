
# 알파벳 26개(a~z)의 출현 횟수를 저장할 리스트 생성
# 처음엔 모두 0으로 초기화
list = [0 for i in range(26)] # [0, 0, 0, 0, 0, ..., 0]   # 길이 26
res = 0

# 첫 번째 문자열 입력받아서 각 문자의 개수를 증가
for ch in input():
    list[ord(ch) - ord('a')] += 1

# 두 번째 문자열 입력받아서 각 문자의 개수를 감소
for ch in input():
    list[ord(ch) - ord('a')] -= 1

# 차이가 난 개수(절댓값의 합)를 모두 더함 → 지워야 할 문자 개수
print(sum(map(abs, list)))

# ord는 캐릭터 값으로 변환
# abs(): 숫자의 절댓값을 반환하는 함수입니다. 예를 들어, abs(-5)는 5가 되고, abs(3)은 3이 됩니다.