# 1477 휴게소 세우기
# https://acmicpc.net/problem/1477

"""
휴게소 N개 + M개 더 세울 생각
- 이미 있는 곳에 또 세울 수 없음
- 고속도로 끝에 세울 수 없음
- 정수 위치에만 세울 수 있음
- M개를 모두 지어야만함
- 휴게소 사이의 길이가 최소가 되도록
"""

"""
sol1. 
1 - 800
82 201 411 555 622 755
1개 더 세우기 : 가장 간격이 넓은 201 - 411 사이에 하나 세우면 될듯 -> 여기서 이분탐색
7개 더 세우기 : 가장 간격이 넓은 거에 세우고 -> 그 다음 간격이 넓은거에 세우고?
-> 그리디?
뭔가... 뭔가가 반례가 있을듯한 느낌 -> 1/3씩 지점에 휴게소를 세울수도 있는데 이건 그냥 반띵
"""

"""
sol2. 
200 701 800
각 구간의 거리를 구함
200 501 99 200
그걸 정렬
99 200 200 501
M (1) 번 더 도로를 세울 수 있음 
정렬 중 가운데꺼 (200) 간격으로 휴게소 세워보고 M개수 세보기 
     -> M이 너무 많으면 간격 늘리기
=> 아니 근데 이건 간격이 일정하지 않은 문제라 안될듯.........
"""

"""
sol3. 
200 1001 1100
각 구간의 거리를 구함
200 901 99 200
그걸 정렬
99 200 200 901
2번 쪼갤 수 있다고 해보자

가운데 값이 최대라고 생각하고 휴게소를 몇 개 더 세워야되는지 확인해보자 -> M 3필요
만약 M이 더 크다면 그거보다 더 작은 199로 쪼갤 수 있다고 보기
M이 더 작다면 그거보다 큰 201로 쪼갤 수 있다고 보기
"""
import sys


def find():
    left = 1
    right = gap[-1]

    while left <= right:
        mid = (left + right) // 2
     #    print(left, mid, right)

        cnt = 0
        for i in range(len(gap) - 1, -1 , -1):
            if gap[i] > mid:
                calc = gap[i] % mid
                calc2 = gap[i] // mid
                if calc == 0:
                    cnt += (calc2 - 1)
                else:
                    cnt += calc2
            else:
                break
     #    print(cnt)

        if cnt <= M:
             right = mid - 1
        else:
             left = mid + 1
    return left


data = sys.stdin.read().split()
N, M, L = int(data[0]), int(data[1]), int(data[2])
tmp = list(map(int, data[3:3+N]))
tmp.append(L)
tmp.sort()

gap = [tmp[0]]
for i in range(1, len(tmp)):
    gap.append(tmp[i] - tmp[i-1])
gap.sort()

# print(gap)

ans = find()

print(ans)


"""
sys.stdin.read()          # "0 1 100\n"
sys.stdin.read().split()  # ['0', '1', '100']
data[3:3+0]               # data[3:3] → []
"""