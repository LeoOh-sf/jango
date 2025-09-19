import sys
sys.stdin = open('input.txt')

def recur(cnt, total, plus, minus, mul, div):
    global min_result
    global max_result
    if cnt == N:
        min_result = min(min_result, total)
        max_result = max(max_result, total)
        return

    if plus > 0:
        recur(cnt + 1, total + nums[cnt], plus-1, minus, mul, div)
    if minus > 0:
        recur(cnt + 1, total - nums[cnt], plus, minus -1, mul, div)
    if mul > 0:
        recur(cnt + 1, total * nums[cnt], plus, minus, mul-1, div)
    if div > 0:
        recur(cnt + 1, int(total / nums[cnt]), plus, minus, mul, div-1)

T = int(input())

for tc in range(1,T+1):
    N = int(input())
    ops = list(map(int, input().split()))
    nums = list(map(int, input().split()))

    min_result = 1e10
    max_result = -1e10

    recur(1, nums[0], ops[0], ops[1], ops[2], ops[3])
    print(f'#{tc} {max_result-min_result}')

