class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        # 1. 배열 전체 합을 루프 전에 한 번만 계산
        total = sum(nums)
        # 현재 인덱스 i 기준 왼쪽 합 (초기 값 0)
        left_sum = 0

        for i in range(len(nums)):
            # 2. 현재 원소 nums[i]를 제외한 오른쪽 합
            right_sum = total - left_sum - nums[i]

            # 왼쪽 합과 오른쪽 합이 같으면 가장 먼저 만난 피벗 인덱스 반환
            if left_sum == right_sum:
                return i
            
            # 3. 다음 인덱스로 넘어가기 전에 현재 값을 왼쪽 합에 누적
            left_sum += nums[i]

        # 조건을 만족하는 인덱스가 없으면 -1 반환
        return -1