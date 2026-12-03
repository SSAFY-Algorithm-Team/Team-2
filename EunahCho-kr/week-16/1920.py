# 1920 수 찾기
# https://acmicpc.net/problem/1920

"""
N
A1 A2 A3 A4 ...
M
M1 M2 M3 M4 ...

M들이 A배열 안에 있는지?

A 배열 정렬
1 2 3 4 5

M 앞부터 이분탐색 
1 이분탐색
3 이분탐색
7 이분탐색 (max보다 크니까 바로 거를 수 있을 듯)
9 이분탐색 (max보다 크니까 바로 거를 수 있을 듯)
5 이분탐색

가장 최근에 나온 max, min 저장해놓고 해당 값보다 크거나 / 작은거 나오면 거기부터 탐색 시작 =>  ..? 아닐수도,, => 흠...안해
그 중간이 나오면 사이에서 탐색
"""


def binary_search(target):
    start = 0
    end = N - 1
    while start <= end:
        mid = (start + end ) // 2

        if A[mid] == target:
            return 1
        elif A[mid] > target:
            end = mid - 1
        else:
            start = mid + 1
    return 0


N = int(input())
A = list(map(int, input().split()))
A.sort()
M = int(input())
C = list(map(int, input().split()))

A_max = A[-1]
A_min = A[0]
for c in C:
    if c > A_max:
        ans = 0
    elif c < A_min:
        ans = 0
    else:
        ans = binary_search(c)
    print(ans)