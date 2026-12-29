class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        # 중복을 제거하고 O(1) 평균 시간으로 포함 여부를 조회하기 위해 집합(set)으로 변환
        set1 = set(nums1)
        set2 = set(nums2)

        # set1 - set2: nums1에만 있는 고유 원소 목록
        # set2 - set1: nums2에만 있는 고유 원소 목록
        diff1 = list(set1 - set2)
        diff2 = list(set2 - set1)

        return [diff1, diff2]