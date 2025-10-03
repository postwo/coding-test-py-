import sys
input = sys.stdin.readline

N = int(input())
good_word_count = 0

for _ in range(N):
    word = input().strip()
    if word.count('A') % 2 == 0 and word.count('B') % 2 == 0:
        good_word_count += 1

print(good_word_count)
