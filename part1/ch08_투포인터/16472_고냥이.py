# get_unique_alphabet_count: 현재 윈도우에서 등장한 서로 다른 알파벳 개수를 반환
def get_unique_alphabet_count(alphabet_count):
    # alphabet_count[i] > 0이면 해당 알파벳이 윈도우 내 존재
    return sum(1 for count in alphabet_count if count > 0)
    # 예: alphabet_count = [1,2,0,...] → 2개의 서로 다른 알파벳 존재 → return 2

# N: 윈도우 내 허용되는 서로 다른 알파벳 최대 개수
N = int(input())
# 문자열 입력
nyang = input()
# 예: N=2, nyang="abcabc"

# 현재 윈도우 내 각 알파벳 개수 저장 배열
alphabet_count = [0] * 26
next_idx = 0   # 슬라이딩 윈도우 오른쪽 끝 인덱스
max_length = 0 # 조건 만족 최대 길이

# i: 윈도우 시작 인덱스
for i in range(len(nyang)):
    # next_idx를 오른쪽으로 이동하며 윈도우 확장
    while next_idx < len(nyang):
        # 현재 문자 추가
        alphabet_count[ord(nyang[next_idx]) - ord('a')] += 1
        # ord('a')=97, ord(nyang[next_idx])-ord('a') → 0~25
        # 예: nyang[next_idx]='c' → ord('c')-ord('a')=2 → alphabet_count[2]+=1
        next_idx += 1

        # 서로 다른 알파벳 수가 N보다 크면 멈추고 현재 문자는 제외
        if get_unique_alphabet_count(alphabet_count) > N:
            next_idx -= 1                    # 윈도우 오른쪽 한 칸 되돌림
            alphabet_count[ord(nyang[next_idx]) - ord('a')] -= 1
            break

    # 최대 길이 갱신
    max_length = max(max_length, next_idx - i)
    # 예: i=0, next_idx=3 → max_length = max(0,3-0)=3

    # 윈도우 왼쪽 문자 제거 (슬라이딩)
    alphabet_count[ord(nyang[i]) - ord('a')] -= 1

# 최종 최대 길이 출력
print(max_length)
