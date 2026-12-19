from collections import deque

DIRECTION = [(-1, 0), (1, 0), (0, -1), (0, 1)]

def solution(board):
    graph = board
    n = len(graph)

    def cells(r, c, d):   # d=0 가로, d=1 세로
        return (r, c), ((r, c+1) if d == 0 else (r+1, c))

    def free(r, c, d):    # 두 칸 모두 범위 안이고 빈칸인지 확인
                          # False일 경우 이동할 수 없는 칸            
        
        for rr, cc in cells(r, c, d):
            if not (0 <= rr < n and 0 <= cc < n):
                return False
            if graph[rr][cc] == 1:
                return False
        return True

    q = deque([(0, 0, 0)])     # 좌표를 이런식으로 다룰 거라, CELLS 함수, FREE 함수가 필요함
                               # 0,0에 세로로 있다는 뜻 
    visited = {(0, 0, 0): 0}   # 상태 -> 걸린 시간
     
    while q:
        r, c, d = q.popleft()
        t = visited[(r, c, d)]
        if (n-1, n-1) in cells(r, c, d):
            return t
        nxt = []
        # 상하좌우 이동 (방향 d는 그대로)
        for dr, dc in DIRECTION:
            nxt.append((r+dr, c+dc, d))

        # 회전
        
        if d == 0:   # 가로 -> 세로
            if free(r-1, c, 0): nxt += [(r-1, c, 1), (r-1, c+1, 1)]
            if free(r+1, c, 0): nxt += [(r, c, 1), (r, c+1, 1)]
            
        else:        # 세로 -> 가로
            if free(r, c-1, 1): nxt += [(r, c-1, 0), (r+1, c-1, 0)]
            if free(r, c+1, 1): nxt += [(r, c, 0), (r+1, c, 0)]
        
        for s in nxt:
            if s not in visited and free(s[0],s[1],s[2]):
                visited[s] = t + 1
                q.append(s)  