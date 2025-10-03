doc = input()
# input() : 사용자로부터 문자열을 입력받는 함수
# 예: 입력 → "ABABABABA" 라고 치면, doc 변수에는 "ABABABABA" 가 저장됨

word = input()
# input() : 역시 문자열 입력받음
# 예: 입력 → "ABA" 라고 치면, word 변수에는 "ABA" 가 저장됨


start_index = 0
# 검색을 시작할 위치를 의미하는 변수
# 처음에는 문서(doc)의 맨 앞(인덱스 0)부터 검색을 시작함

count = 0
# 단어(word)가 몇 번 등장했는지 세는 변수
# 처음에는 0으로 초기화


while True:
    # 무한 반복문 시작
    # break 문을 만나면 종료됨

    find_index = doc.find(word, start_index)
    # str.find(substring, start) : 문자열에서 특정 부분 문자열(substring)을 찾는 메서드
    # - substring이 존재하면, 발견된 "첫 번째 위치의 인덱스"를 반환
    # - substring이 없으면 -1을 반환
    # - start 매개변수를 주면, 해당 인덱스부터 검색 시작

    # 예:
    # "ABABABABA".find("ABA", 0) → 0 (맨 처음 "ABA" 발견)
    # "ABABABABA".find("ABA", 2) → 2 (인덱스 2부터 시작해서 발견)
    # "ABABABABA".find("XYZ", 0) → -1 (없는 단어이므로 -1 반환)


    if find_index < 0:
        # 만약 찾은 인덱스가 -1 이라면 (즉, 더 이상 word가 없으면)
        break
        # 반복문 종료


    start_index = find_index + len(word)
    # 찾은 위치 바로 다음부터 검색을 이어가도록 start_index 갱신
    # len(word): 문자열의 길이를 반환하는 함수
    # 예: len("ABA") → 3
    # word가 "ABA"이고, find_index가 0이라면 → start_index = 0 + 3 = 3


    count += 1
    # 찾을 때마다 개수(count) 증가


print(count)
# 최종적으로 word가 몇 번 등장했는지 출력
# 예:
# doc = "ABABABABA", word = "ABA"
# 검색 과정:
#   첫 번째 "ABA" 발견 (index 0) → count = 1
#   다음 검색 시작 위치 = 0 + 3 = 3
#   두 번째 "ABA" 발견 (index 4) → count = 2
#   다음 검색 시작 위치 = 4 + 3 = 7
#   그 뒤에는 더 이상 없음
# 결과 출력: 2