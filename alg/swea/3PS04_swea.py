def cal_synergy(li):
    total = 0
    for i in range (len(li)):
        for j in range (i+1, len(li)):
            total += arr[li[i]][li[j]] + arr[li[j]][li[i]]
    return total
def get_synergy():
    a_list, b_list = [], []
    for i in range (N):
        if visited[i]:
            a_list.append(i)
        else:
            b_list.append(i)
    return cal_synergy(a_list), cal_synergy(b_list)

def recur(cnt, prev):
    global min_ans
    if cnt == N//2:
        a_total, b_total = get_synergy()
        min_ans = min(min_ans, abs(a_total-b_total))
        return
    
    for food_number in range(prev+1, N):
        if visited[food_number]:
            continue
        visited[food_number] =1
        recur(cnt+1, food_number)
        visited[food_number] = 0

T = int(input())
for tc in range (1, T+1):
    N = int(input())
    arr = [list(map(int, input().split())) for _ in range (N)] 
    visited = [0] * N
    min_ans = 21e8
    recur(0,0)
    print(f'#{tc} {min_ans}')