N, M, L = map(int, input().split())
arr = list(map(int, input().split()))
arr = [0] + arr + [L]
arr.sort()
left = 1
right = L
while left <= right:
    mid = (left+right)//2
    cnt = 0
    for i in range(N+1):
        a = arr[i]
        b = arr[i+1]
        while a +mid < b:
            cnt +=1
            a += mid
    if cnt <= M:
        right = mid -1
    else:
        left = mid+1
        
print(left)