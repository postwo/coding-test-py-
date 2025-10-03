def is_palindrome(x, base):
    """
    x를 base 진수로 바꿨을 때 회문(Palindrome)인지 확인하는 함수
    반환값: 회문이면 1, 아니면 0
    """
    digit = []
    # base 진수로 변환한 각 자리수를 저장할 리스트

    while x > 0:
        digit.append(x % base)
        # x를 base로 나눈 나머지 → 현재 자릿수
        # 예: x=10, base=2 → 10%2=0, 5%2=1, 2%2=0, 1%2=1
        x //= base
        # x를 base로 나눈 몫으로 업데이트
        # 예: x=10, base=2 → x//=2 → x=5

    for i in range(len(digit) // 2):
        # 리스트 앞과 뒤를 비교
        if digit[i] != digit[-i - 1]:
            return 0
            # 한 쌍이라도 다르면 회문 아님
    return 1
    # 모든 비교가 통과하면 회문

T = int(input())
# 테스트 케이스 수 입력
# 예: T=3

for _ in range(T):
    X = int(input())
    # 확인할 정수 입력
    # 예: X=9

    ans = 0
    # 회문 여부 저장

    for i in range(2, 65):
        # 2~64진수까지 확인
        ans = is_palindrome(X, i)
        # X를 i진수로 바꾼 후 회문인지 확인
        if ans:
            break
            # 회문이면 더 이상 확인할 필요 없음

    print(ans)
    # 회문이면 1, 아니면 0 출력