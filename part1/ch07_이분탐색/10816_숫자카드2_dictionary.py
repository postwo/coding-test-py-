N = int(input())
# N: 내 카드 개수 입력
# 예: 입력 "5" → N = 5

cards = {}
# cards: 각 카드 숫자의 등장 횟수를 저장할 딕셔너리 생성
# 키(key): 카드 숫자, 값(value): 등장 횟수

for card in list(input().split()):
    # input().split() : 공백 기준으로 카드 숫자 입력을 리스트로 변환
    # list()는 split() 결과가 이미 리스트이므로 생략 가능
    # 예: 입력 "6 3 2 10 10" → ["6","3","2","10","10"]
    if card not in cards:
        cards[card] = 0
        # 딕셔너리에 처음 등장하는 카드이면 0으로 초기화
    cards[card] += 1
    # 등장할 때마다 1씩 증가
    # 예: "10" → 처음 등장 0→1, 두 번째 등장 1→2

M = int(input())
# M: 확인할 카드 개수
# 예: 입력 "8" → M = 8

print(' '.join(str(cards.get(card, 0)) for card in input().split()))
# input().split(): 확인할 카드 입력을 리스트로 변환
# cards.get(card, 0): 딕셔너리에서 card 키의 값 조회, 없으면 0 반환
# ' '.join(...): 결과를 공백으로 구분하여 문자열로 연결
# 예: 입력 "6 7 10 3 2 5 10 10" → 출력 "1 0 2 1 1 0 2 2"
# 각 숫자가 내 카드에서 몇 번 등장했는지 순서대로 출력
