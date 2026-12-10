from bisect import bisect_left

N = int(input())
arr = list(map(int, input().split()))

lis = []

for num in arr:
    if not lis or num > lis[-1]:
        lis.append(num)
    else:
        idx = bisect_left(lis,num)
        lis[idx] = num
print(len(lis))