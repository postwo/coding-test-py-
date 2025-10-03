import sys
input = sys.stdin.readline

N = int(input())
A = list(map(int, input().split()))
ans = [-1] * N  # 기본값은 -1
stack = []  # 아직 오큰수를 못 찾은 인덱스 저장

for i in range(N):
    # 현재 값이 스택 top의 원소보다 크면, 오큰수 확정
    while stack and A[stack[-1]] < A[i]:
        ans[stack.pop()] = A[i]
    stack.append(i)

print(" ".join(map(str, ans)))