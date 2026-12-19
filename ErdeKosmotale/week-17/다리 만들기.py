# 수ㅟ움

from collections import deque

DIRECTION = [(-1,0), (1,0), (0,-1), (0,1)]

N = int(input())

board = [list(map(int,input().split())) for _ in range(N)]

lst = [[0] * N for _ in range(N)]
dist = [[0] * N for _ in range(N)] #각 격자별 거리??

# 다리 별 고유번호 매기기

num = 0

for i in range(N):
    for j in range(N):

        if(board[i][j] == 1 and lst[i][j] == 0):

            num += 1

            queue = deque()
            queue.append((i,j))
            lst[i][j] = num
 
            while queue:

                c_row, c_col = queue.popleft()

                for r , c in DIRECTION:

                    n_row = c_row + r
                    n_col = c_col + c

                    if 0 <= n_row < N and 0 <= n_col < N:

                        if(board[n_row][n_col] == 1 and lst[n_row][n_col] == 0):

                            lst[n_row][n_col] = num
                            queue.append((n_row,n_col))

# 0을 거쳐서 다른 숫자에 닿으면 거리인 것 같은데

q = deque()
for i in range(N):
    for j in range(N):
        if board[i][j] == 1:
            dist[i][j] = 0
            q.append((i, j))

# 대륙(1이상) -> 0(바다) --> 다리를 놓기 시작하는거
# 0(바다) --> 대륙 --> 다리를 다 놓은거

ans = float('inf')

while q:

    c_row , c_col = q.popleft()

    # 현재 보고 있는 격자

    for r, c in DIRECTION:

        n_row = c_row + r
        n_col = c_col + c

        if not (0<=n_row<N and 0<=n_col<N):
            continue

        if lst[n_row][n_col] == 0: # 대륙 -> 0   0 -> 0

            lst[n_row][n_col] = lst[c_row][c_col]
            dist[n_row][n_col] = dist[c_row][c_col] + 1
            q.append((n_row,n_col))

        elif lst[n_row][n_col] != lst[c_row][c_col]:

            ans = min(ans, dist[c_row][c_col] + dist[n_row][n_col])

print(ans)
        








                            
                        

                    


        

