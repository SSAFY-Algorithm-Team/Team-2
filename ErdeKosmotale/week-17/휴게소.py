N, M, L = map(int, input().split())
lst = [0] + sorted(map(int, input().split())) + [L]
gaps = [lst[i] - lst[i-1] for i in range(1, len(lst))]

low = 1
high = L

ans = high

while(low <= high):

    mid = (low+high) // 2
    needs = sum((g-1)//mid for g in gaps)

    if(needs<=M):

        high = mid - 1
        ans = mid
        
    else:
        low = mid + 1

print(ans)        

# N , M , L = map(int,input().split())

# #현재 휴게소의 수, 추가 휴게소 수, 고속도로 길이

# lst = list(map(int,input().split()))

# lst.append(L)
# lst.append(1)

# lst.sort()

# lst_dist = []

# for i in range(1,N+2):

#     cal_dist = (lst[i] - lst[i-1]) + 1

#     lst_dist.append(cal_dist)

# for _ in range(M):

#     t=max(lst_dist)

#     lst_dist.remove(t)

#     lst_dist.append((t//2))

# print((lst_dist))

# # 잠만 이진트리로 풀어야 안에 정렬을 보장할 수가 있음.
# # 그냥 리스트로는 안됨
# # 근데 이진트리로 풀어도 이렇게 풀면 정답 안됨.
