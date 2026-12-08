# 10775 공항
# https://acmicpc.net/problem/10775


"""
공항에는 G개의 게이트가 있으며 각각은 1에서 G까지의 번호를 가지고 있다.
공항에는 P개의 비행기가 순서대로 도착할 예정이며, 당신은 i번째 비행기를 1번부터 gi (1 ≤ gi ≤ G) 번째 게이트중 하나에 영구적으로 도킹하려 한다. 
비행기가 어느 게이트에도 도킹할 수 없다면 공항이 폐쇄되고, 이후 어떤 비행기도 도착할 수 없다.
승원이는 비행기를 최대 몇 대 도킹시킬 수 있는가?
"""

"""
sol1. 
비행기 오는대로 하나씩 세워보기
1번 비행기(4)가 오면 1 - 4 중에 세워보기 => 후보 4개
2번 비행기(3)가 오면 이전 리스트에서 1-3 ..
==> 후보가 끝없이 많아짐
"""

"""
sol2.
가장 큰 숫자에 도킹 -> 도킹한건 find 함수로 얘보다 작고 빈 곳으로 찾아감 -> parent 리스트에 저장
parent[x] = 0이면 정지
"""


def find(x):
    if x != parents[x]:
        parents[x] = find(parents[x])
    return parents[x]


def union(x, y):
    x = find(x)
    y = find(y)
    if x < y:
        parents[y] = x
    else:
        parents[x] = y


G = int(input())
P = int(input())
parents = [i for i in range(G + 1)]

cnt = 0
for _ in range(P):
    # print(parents)
    N = int(input())
    # parents[N] == N이면 그대로 냅둠 (가장 큰 게이트에 도킹)
    # 그리고 union(N - 1, N) => 그 바로 전 게이트에 도킹하도록 유도
    if N == parents[N]:
        union(N, N - 1)
    # parents[N] != N이면 find(N) -> 지금의 대표 찾아가기 
    # => 만약 이 대표 노드가 0이면 break
    # => 그게 아니면 union(찾은 대표 노드, 찾은 대표노드 - 1)
    else:
        P = find(N)
        if P == 0:
            break
        else: 
            union(P, P - 1)

    cnt += 1

print(cnt)

        

## if N == parents[N]: 처럼 조건분기 안해도 되는듯
## 사실 아직 뭔지 잘 이해안됨,,ㅎㅎ; (참고한 코드는 아래에!)

"""
def find_parent(x):
    if x != parent[x]:
        parent[x] = find_parent(parent[x])
    return parent[x]


def union_parent(x, y):
    x = find_parent(x)
    y = find_parent(y)
    if x < y:
        parent[y] = x
    else:
        parent[x] = y


G = int(input())
P = int(input())

parent = [i for i in range(G+1)]
plane = []
for _ in range(P):
    plane.append(int(input()))

count = 0
for p in plane:
    x = find_parent(p)
    if x == 0:
        break
    union_parent(x, x-1)
    count += 1

print(count)

"""