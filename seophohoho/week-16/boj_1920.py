# 시간 초과 코드 (리스트)

# n = int(input())
# nums = list(map(int,input().split()))
# m = int(input())
# targets = list(map(int,input().split()))

# for target in targets:
#     if target in nums:
#         print("1")
#     else:
#         print("0")

# 통과 코드 (set)

# n = int(input())
# nums = set(map(int, input().split()))
# m = int(input())
# targets = list(map(int, input().split()))

# for target in targets:
#     if target in nums:
#         print("1")
#     else:
#         print("0")

# 통과 코드 (이진 탐색)

# n = int(input())
# nums = list(map(int,input().split()))
# m = int(input())
# targets = list(map(int,input().split()))

# nums.sort()

# def solve(target):
#     start = 0
#     end = n - 1

#     while start <= end:
#         mid = (start + end) // 2

#         if nums[mid] == target:
#             return 1

#         elif nums[mid] < target:
#             start = mid + 1

#         else:
#             end = mid - 1

#     return 0


# for target in targets:
#     print(solve(target))
