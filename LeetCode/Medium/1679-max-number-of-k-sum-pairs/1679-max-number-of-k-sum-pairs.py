class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        # 아직 짝을 못 찾은 숫자들의 남은 개수를 기록
        counts: dict[int, int] = {}
        count = 0

        for num in nums:
            needed = k - num

            # 필요한 짝(k - num)이 이전에 남아 있다면 바로 쌍을 만듦
            if counts.get(needed, 0) > 0:
                count += 1
                counts[needed] -= 1
            else:
                # 짝이 아직 없다면 현재 숫자를 대기열(개수 + 1)에 저장
                counts[num] = counts.get(num, 0) + 1
        
        return count