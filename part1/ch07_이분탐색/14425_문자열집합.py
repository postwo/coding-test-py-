N, M = map(int, input().split())
# N: 내 단어장 단어 수
# M: 확인할 단어 수
# 예: 입력 "5 3" → N=5, M=3

li = sorted(list(input().rstrip() for _ in range(N)))
# input().rstrip() : 한 줄 입력받아 우측 공백 제거
# 리스트 내포(list comprehension)로 N개의 단어 입력받아 리스트 생성
# sorted() : 오름차순 정렬
# 예: 입력 "apple", "banana", "carrot", "date", "egg" → ['apple','banana','carrot','date','egg']

def is_exist(x):
    # 이진 탐색으로 단어 x 존재 여부 판단
    l, r = 0, N - 1
    while l <= r:
        m = (l + r) // 2
        # 중간 인덱스 계산
        if li[m] == x:
            return True
            # 단어를 찾으면 True 반환
        if li[m] < x:
            l = m + 1
            # 중간 값이 x보다 작으면 오른쪽 절반 탐색
        else:
            r = m - 1
            # 중간 값이 x보다 크면 왼쪽 절반 탐색
    return False
    # 단어를 찾지 못하면 False 반환

cnt = 0
# cnt: 존재하는 단어 개수 카운트

for x in [input().rstrip() for _ in range(M)]:
    # M개의 단어를 입력받아 리스트 생성
    if is_exist(x):
        cnt += 1
        # 단어가 존재하면 카운트 증가
        # 예: x='banana', li=['apple','banana','carrot','date','egg'] → True → cnt+=1

print(cnt)
# 존재하는 단어 개수 출력
# 예: 입력 "banana","fig","egg" → 'banana'와 'egg' 존재 → 출력 2
