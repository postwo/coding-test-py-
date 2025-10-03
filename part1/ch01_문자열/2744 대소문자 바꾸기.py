
s = input()

ans = ""

for c in s:

    # if c.isupper() 이게 기준이다
    # 만약 문자가 대문자라면 -> 소문자로 변환하여 추가
    # 대문자가 아니라면(소문자 or 다른 문자) -> 대문자로 변환하여 추가
    ans += c.lower() if c.isupper() else c.upper()

print(ans)