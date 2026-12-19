def find(x):

    if(x!=parent[x]):

        parent[x] = find(parent[x])

        return parent[x]

    return parent[x]

def union(x,y):

    x = find(x)
    y = find(y)

    if(x<y):

        parent[x] = parent[y]

    else:
        parent[y] = parent[x]


N, M, K = map(int,input().split())

cost_friends = list(map(int,input().split()))

parent = [i for i in range(N+1)]

dict_friends = {}

for _ in range (M):

    v , w = map(int,input().split())

    union(v,w)




for i in range(1,N+1):

    s = find(i)

    if s not in dict_friends:

        dict_friends[s] = min(cost_friends[s-1],cost_friends[i-1])

    else:
        dict_friends[s] = min(dict_friends[s],cost_friends[s-1],cost_friends[i-1])

# --> 집단 수만큼 원소가 있고, 각 집단의 가장 값싼 값이 value로 들어가 있음.

all_cost = 0

for cost in dict_friends.values():

    all_cost += cost

if(all_cost<=K):

    print(all_cost)

else:
    print("Oh no")