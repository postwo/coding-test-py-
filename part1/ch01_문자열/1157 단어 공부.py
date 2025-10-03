# collections 모듈에서 Counter 클래스를 가져옵니다.
# Counter는 데이터에서 각 요소의 개수를 쉽게 셀 수 있는 자료구조입니다.
# 예: Counter("MISSISSIPPI") -> Counter({'I': 4, 'S': 4, 'P': 2, 'M': 1})
from collections import Counter

# 사용자 입력을 받고, 대문자로 변환 후 Counter에 저장
# input() : 사용자로부터 문자열 입력 받기
# .upper() : 문자열을 모두 대문자로 변환
# Counter() : 문자열의 각 문자 등장 횟수를 세어 딕셔너리 형태로 저장
# 예: 입력 "Mississippi" -> "MISSISSIPPI" -> Counter({'I':4, 'S':4, 'P':2, 'M':1})
counter = Counter(input().upper())

# 가장 많이 나온 문자가 여러 개인지 확인
# len(counter) > 1 : 문자가 2개 이상 있는지 확인
# counter.most_common() : 등장 횟수 순으로 (문자, 횟수) 튜플 리스트 반환
# 예: Counter({'I':4, 'S':4, 'P':2, 'M':1}).most_common() -> [('I',4), ('S',4), ('P',2), ('M',1)]
# counter.most_common()[0][1] : 가장 많이 나온 문자의 횟수 (예: 4)
# counter.most_common()[1][1] : 두 번째로 많이 나온 문자의 횟수 (예: 4)
if len(counter) > 1 and counter.most_common()[0][1] == counter.most_common()[1][1]:
    # 가장 많이 나온 문자가 두 개 이상이라면 '?' 출력
    # 예: "MISSISSIPPI" -> 'I' 4번, 'S' 4번 -> 출력 '?'
    print('?')
else:
    # 그렇지 않으면 가장 많이 나온 문자 출력
    # counter.most_common()[0][0] : 가장 많이 나온 문자의 값
    # 예: "APPLE" -> Counter({'P':2, 'A':1, 'L':1, 'E':1}) -> 출력 'P'
    print(counter.most_common()[0][0])