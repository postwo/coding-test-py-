import sys
# sys 모듈 임포트 → stdin.readline 사용 가능
input = sys.stdin.readline
# input() 대신 빠른 입력 처리용 sys.stdin.readline 사용

N = int(input())
# 로그 기록 개수 입력
# 예: 입력 "4" → N = 4

logs = set()
# set() → 중복 불가, 순서 없음
# 로그인/로그아웃 상태 추적 용도
# 예: 현재 온라인인 사용자 이름 저장

for _ in range(N):
    name, log = input().split()
    # 한 줄 입력 → 이름과 상태(log) 분리
    # 예: 입력 "alice enter" → name="alice", log="enter"

    if name in logs:
        # 이미 logs에 있으면 → 로그아웃 처리
        logs.remove(name)
        # set.remove(x) → x 요소 제거
        # 예: logs={"alice"} → remove("alice") → logs=set()
    else:
        # logs에 없으면 → 로그인 처리
        logs.add(name)
        # set.add(x) → x 요소 추가
        # 예: logs=set() → add("alice") → logs={"alice"}

for name in sorted(logs, reverse=True):
    # sorted() → 리스트 반환, reverse=True → 내림차순
    # 예: logs={"alice","bob"} → sorted(...,reverse=True) → ["bob","alice"]
    print(name)
    # 온라인 상태인 사람 이름 출력
    # 예 출력:
    # bob
    # alice
