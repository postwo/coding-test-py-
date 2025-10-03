import sys

# 모음 여부 확인 함수
# c: 문자
# a, e, i, o, u 중 하나면 True 반환
def is_vowel(c):
    return c == 'a' or c == 'e' or c == 'i' or c == 'o' or c == 'u'

# 재귀적으로 암호 생성
# length: 현재 암호 길이
# index: 입력 알파벳에서 선택할 위치
# vowel_cnt: 현재까지 선택된 모음 개수
def generate(length, index, vowel_cnt):
    if length == l:  # 목표 길이 l에 도달했으면
        if vowel_cnt >= 1 and l - vowel_cnt >= 2:  # 모음 1개 이상, 자음 2개 이상
            print(''.join(password))  # 완성된 암호 출력
        return
    if index < c:  # 아직 선택할 알파벳이 남아있으면
        password[length] = input[index]  # 현재 위치 선택
        v = 1 if is_vowel(input[index]) else 0  # 모음이면 1, 아니면 0
        # 선택한 경우 재귀
        generate(length + 1, index + 1, vowel_cnt + v)
        password[length] = 0  # 선택 취소
        # 선택하지 않은 경우 재귀
        generate(length, index + 1, vowel_cnt)

# 입력: l=암호 길이, c=알파벳 개수
# 예시 입력: "4 6" → l=4, c=6
l, c = map(int, sys.stdin.readline().split())

# 입력 알파벳 리스트
# 예시 입력: "a t c i s w" → input=['a','t','c','i','s','w']
input = sys.stdin.readline().split()

# 현재 암호를 저장할 리스트
password = [0] * l

# 알파벳 정렬 → 사전순 출력
input.sort()

# 재귀 호출 시작
generate(0, 0, 0)
