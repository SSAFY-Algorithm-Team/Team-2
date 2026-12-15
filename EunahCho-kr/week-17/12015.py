# 12015 가장 긴 증가하는 부분 수열 2
# https://acmicpc.net/problem/12015


"""
A = {10, 20, 10, 30, 20, 50} 인 경우
가장 긴 증가하는 부분 수열은 A = {10, 20, 30, 50} 이고, 길이는 4
크기 N (1 ≤ N ≤ 1,000,000)
"""


# [이분탐색 정리]  전제: arr는 정렬된 상태
#
# 1. while left <= right 인 이유
#    - left == right 는 끝난 게 아니라 "후보가 1개 남은 상태"라서 확인해야 함
#    - 조건과 갱신은 세트!
#      left <= right : left = mid + 1, right = mid - 1
#      left <  right : left = mid + 1, right = mid (끝나고 arr[left] 확인)
#
# 2. arr[mid] == target 이면 바로 끝내도 되나?
#    - 존재 여부 / 아무 위치 하나 -> 바로 return
#    - 첫 위치 / 마지막 위치 / 개수 -> answer에 저장하고 계속 탐색
#
# 3. = 는 어느 쪽에 붙이나?
#    - == 를 먼저 따로 처리했으면 상관없음
#    - 분기가 2개면 결과가 달라짐
#      target <= now -> right = mid - 1 : 종료 후 left  = 첫 위치
#      target >= now -> left  = mid + 1 : 종료 후 right = 마지막 위치
#      (target이 없을 수 있으면 인덱스 범위와 값 확인 필요)

# 4. 중복값 있는 경우 이분탐색법

# def find_first(arr, target):
#     left, right = 0, len(arr) - 1
#     answer = -1
#     while left <= right:
#         mid = (left + right) // 2
#         if arr[mid] == target:
#             answer = mid       # 저장해두고
#             right = mid - 1    # 왼쪽 더 탐색 (마지막 위치는 left = mid + 1)
#         elif arr[mid] < target:
#             left = mid + 1
#         else:
#             right = mid - 1
#     return answer

# 개수 = bisect_right(arr, target) - bisect_left(arr, target)