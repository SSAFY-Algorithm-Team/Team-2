N, M, k = map(int,input().split())
cost = list(map(int, input().split()))
arr =[]
for _ in range(M):
    a, b = map(int,input().split())
    arr.append((a,b))

parent = list(range(N+1))
def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]

def union(a,b):
    root_a = find(a)
    root_b = find(b)
    
    if root_a != root_b:
        parent[root_b] = root_a

for x,y in arr:
    union(x,y)
min_cost = {}
for i in range(1, N+1):
    root = find(i)
    
    if root not in min_cost:
        min_cost[root] = cost[i-1]
    else:
        min_cost[root] = min(min_cost[root], cost[i-1])

total = sum(min_cost.values())

print(total if total <=k else 'Oh no')