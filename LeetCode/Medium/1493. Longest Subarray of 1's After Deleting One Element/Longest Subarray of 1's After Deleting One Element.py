class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        # 슬라이딩 윈도우의 왼쪽 시작 인덱스
        left = 0 
        # 현재 윈도우 안에 포함된 0의 개수
        zero_count = 0
        # 원소 1개를 삭제한 뒤 만들 수 있는 연속된 1의 최대 길이
        max_len = 0

        # 윈도우의 오른쪽 끝을 한 칸씩 확장하며 순회
        for right in range(len(nums)):
            if nums[right] == 0:
                # 새로 들어온 원소가 0이면 0의 개수를 1늘림
                zero_count += 1
            
            # 윈도우 안의 0 개수가 1개를 넘으면, 조건을 만족할 때까지 왼쪽 포인터를 당김
            while zero_count > 1:
                if nums[left] == 0:    
                    # 빠지는 왼쪽 원소가 0이었다면 0의 개수를 1감소
                    zero_count -= 1
                # 왼쪽 포인터를 오른쪽으로 한 칸 이동
                left += 1
            
            # 현재 유효한 윈도우[left, right]에서 원소 1개를 지웠을 때 남는 원소 개수를 계산해 max_len 갱신
            max_len = max(max_len, right - left)

        return max_len

            
