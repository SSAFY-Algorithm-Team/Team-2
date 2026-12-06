# 16562 친구비
# https://acmicpc.net/problem/16562

"""
N M k
A1 A2 A3 ... (N개)  -> 각 친구의 친구비
v w
v w
.
.
.
(M개) -> 친구관계 나타냄

친구로 만드는데 드는 최소비용 출력 => 친구로 못만들면 "Oh no"
"""

"""
친구 목록 union => O(logN)

각 집합에서 최소 비용 골라서 더함 O(N) => 더하다가 k넘어가면 oh no 출력 / 끝까지 가면 그 값 출력
"""


def find(x):
    if x != parent[x]:
        parent[x] = find(parent[x])
    return parent[x]


def union(x, y):
    x = find(x)
    y = find(y)

    if x > y:
        parent[x] = y
    else:
        parent[y] = x


def solve():
    total = 0
    for _, lst in disjoint.items():
        m = float('inf')
        for l in lst:
            m = min(m, A[l])
        total += m
        # print(m, total)

        if total > K:
            return "Oh no"

    return total
            

N, M, K = map(int, input().split())
A = list(map(int, input().split()))

parent = [i for i in range(N + 1)]

for _ in range(M):  # union find
    x, y = map(int, input().split())
    union(x, y) 


for i in range(N):  # 마지막으로 연결 안된애들 연결 -> 이렇게 모든 애들을 해야되나...?
    parent[i] = find(parent[i])


# parent는 대표 노드로 이뤄진 리스트
# 대표 노드가 같은 애들끼리 인덱스 번호 묶기 -> 딕셔너리로
disjoint = {i: [] for i in set(parent[1:])}
for i, p in enumerate(parent[1:]):
    disjoint[p].append(i)
# print(disjoint)


# 딕셔너리 돌며 한 키에서 A[인덱스]가 가장 작은 값 더함 => 중간에 이 값이 k를 넘어가면 Oh no => 함수로 만들기
ans = solve()

print(ans)
