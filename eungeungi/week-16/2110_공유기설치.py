N, C = map(int, input().split())
arr = []

for _ in range(N):
    arr.append(int(input()))

arr.sort()

left = 1
right = arr[-1] - arr[0]

while left <= right:
    mid = (left + right) // 2 

    sharing = [arr[0]] 
    for i in range(1, N):
        if arr[i] >= sharing[-1] + mid:
            sharing.append(arr[i])

    if len(sharing) < C:
        right = mid - 1
    else:
        left = mid + 1 

print(right)

