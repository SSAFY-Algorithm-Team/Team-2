K, N = map(int, input().split())

arr = []
for _ in range(K):
    arr.append(int(input()))

right = max(arr)
left = 1

while left <= right:
    mid = (left + right) // 2

    cnt = 0
    for i in range(K):
        cnt += arr[i] // mid

    if cnt < N:
        right = mid - 1
    else:
        left = mid + 1

print(right)