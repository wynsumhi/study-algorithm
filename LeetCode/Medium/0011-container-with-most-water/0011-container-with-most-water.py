class Solution:
    def maxArea(self, height: list[int]) -> int:
        # 양쪽 끝에서 시작하는 두 포인터 초기화
        left = 0
        right = len(height) - 1
        result = 0

        # 두 포인터가 만나기 전까지만 탐색 (O(n) 시간 복잡도)
        while left < right:
            # 가로 길이: 두 기둥의 인덱스 차이
            width = right - left
            # 세로 길이 : 두 기둥 중 더 낮은 쪽 높이
            current_height = min(height[left], height[right])
            # 현재 넓이로 최댓값 갱신
            result = max(result, width * current_height)

            # 더 낮은 기둥 쪽 포인터를 안쪽으로 이동
            if height[left] < height[right]:
                left += 1
            else: 
                right -= 1
        
        return result