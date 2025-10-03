import sys
input = sys.stdin.readline

# m: 선택할 길이, n: 문자 개수
m, n = map(int, input().split(' '))
# chars: 입력된 문자, 정렬하여 사전순 조합 생성
chars = sorted(input().strip().split(' '))
# 예: chars = ['a', 'c', 't', 'i', 'v', 'e'] → ['a', 'c', 'e', 'i', 't', 'v']

# used 배열: 인덱스 기준 사용 여부 (여기선 순서 조합이므로 필요 없음)
used = [0] * n
# selected 배열: 선택한 문자 인덱스를 저장
selected = [0] * m

# 모음 여부 판단 함수
def is_vowel(x: str):
    return x in "aeiou"

# k: 현재 선택 위치 (0~m-1)
def rec_func(k):
    if k == m:
        # m개 선택 완료 시 모음/자음 조건 확인
        vowel, consonant = 0, 0
        for x in selected:
            if is_vowel(chars[x]):
                vowel += 1
            else:
                consonant += 1

        # 모음 최소 1개, 자음 최소 2개
        if (vowel >= 1) and (consonant >= 2):
            # 조건 만족 시 조합 출력
            for x in selected:
                print(chars[x], end='')
            print()

    else:
        # k=0: 처음이므로 -1, 아니면 이전 선택 인덱스
        st = -1 if k == 0 else selected[k - 1]

        # st+1부터 n까지 선택 (조합이므로 이전 인덱스보다 큰 값만 선택)
        for i in range(st + 1, n):
            selected[k] = i  # k번째 위치에 i 선택
            rec_func(k + 1)  # 다음 위치 재귀
            selected[k] = 0  # 선택 취소 (백트래킹)

# 재귀 시작
rec_func(0)
