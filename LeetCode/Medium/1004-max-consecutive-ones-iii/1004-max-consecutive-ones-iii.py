class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        # left: 현재 슬라이딩 윈도우의 시작 인덱스
        # zero_count: 현재 윈도우 [left, right] 안에 포함된 0의 개수 (최대 k개까지 허용)
        # max_len: 조건을 만족하는 연속 구간 길이의 최댓값
        left = 0
        zero_count = 0
        max_len = 0

        # right를 0부터 끝까지 한 칸씩 이동하며 윈도우의 오른쪽 끝을 확장
        for right in range(len(nums)):
            # 새로 윈도우에 포함된 원소 nums[right]가 0이면 zero_count 증가
            if nums[right] == 0:
                zero_count += 1

            # 윈도우 내 0의 개수가 허용 한도 k를 초과했다면,
            # 조건(zero_count <= k)을 다시 만족할 때까지 left를 오른쪽으로 이동해 윈도우 축소
            while zero_count > k:
                # 윈도우 왼쪽 끝(nums[left])이 0이었다면 윈도우에서 빠지므로 zero_count 감소
                if nums[left] == 0:
                    zero_count -= 1
                left += 1

            # 현재 [left, right]는 0이 k개 이하인 유효한 구간이므로 길이(right - left + 1)로 최댓값 갱신
            max_len = max(max_len, right - left + 1)

        return max_len