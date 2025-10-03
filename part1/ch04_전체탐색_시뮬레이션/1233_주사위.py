S1, S2, S3 = map(int, input().split())
# 세 개의 주사위 면 수 입력
# S1, S2, S3: 각각 주사위 면 수
# 예: 입력 "6 6 6" → S1=6, S2=6, S3=6

sum = [0] * 81
# 합계별 등장 횟수 저장 리스트
# 최대 합: 20면체 3개까지 고려해 충분히 큰 크기 81
# 예: 6+6+6=18 < 81 → 안전

for i in range(1, S1 + 1):
    for j in range(1, S2 + 1):
        for k in range(1, S3 + 1):
            sum[i + j + k] += 1
            # i+j+k 합이 나오면 count 1 증가
            # 예: i=1, j=1, k=1 → sum[3]+=1
            # 3~S1+S2+S3까지 모든 합 기록

print(sum.index(max(sum)))
# sum 리스트에서 가장 많이 나온 합(max) 위치(index) 출력
# 예: 세 6면체 주사위 → 가장 많이 나오는 합 = 10, 11, 12 중 하나
# 파이썬 index()는 첫 번째 등장 인덱스 반환 → 문제 조건 만족