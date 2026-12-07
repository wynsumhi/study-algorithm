class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        # 1. 첫 번째 윈도우(0 ~ k-1) 합으로 초기화 (0으로 설정 시 음수 구간 판별 불가)
        current_sum = sum(nums[:k])
        max_sum = current_sum

        # 2. i = k 부터 끝까지 한 칸씩 슬라이딩
        for i in range(k, len(nums)):
            # 새로 들어온 원소(nums[i])를 더하고, 빠져나간 원소(nums[i - k])를 뻄
            current_sum += nums[i] - nums[i - k]

            if current_sum > max_sum:
                max_sum = current_sum
                    
        return max_sum / k