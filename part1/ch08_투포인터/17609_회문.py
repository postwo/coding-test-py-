# 문자열 s가 회문인지 확인하는 함수
def is_palindrome(s):
    # s[::-1] → 문자열을 뒤집음
    # s == s[::-1] → 앞뒤가 같으면 True, 아니면 False
    # 예: s="aba" → "aba" == "aba" → True
    # 예: s="abc" → "abc" == "cba" → False
    return s == s[::-1]

# 테스트 케이스 개수 입력
T = int(input())

# 각 테스트 케이스 처리
for _ in range(T):
    s = input()  # 검사할 문자열 입력
    # 예: s="abca"

    ans = 0  # 결과 변수: 0=회문, 1=한 글자 삭제 후 회문, 2=불가능
    l, r = 0, len(s) - 1  # 왼쪽/오른쪽 포인터 설정

    while l <= r:
        if s[l] != s[r]:
            # 좌우 문자가 다르면, 한쪽 문자 제거 후 회문인지 확인
            # s[l+1:r+1] → 왼쪽 문자 제거, 오른쪽은 그대로
            # s[l:r] → 오른쪽 문자 제거, 왼쪽은 그대로
            if is_palindrome(s[l + 1:r + 1]) or is_palindrome(s[l:r]):
                ans = 1  # 한 글자 제거로 회문 가능
            else:
                ans = 2  # 한 글자 제거로도 회문 불가능
            break  # 더 이상 검사할 필요 없음

        # 좌우 문자가 같으면 포인터를 안쪽으로 이동
        l += 1
        r -= 1

    # 좌우 문자 다름 없이 끝까지 검사했다면 ans=0 그대로 → 완전 회문
    print(ans)
