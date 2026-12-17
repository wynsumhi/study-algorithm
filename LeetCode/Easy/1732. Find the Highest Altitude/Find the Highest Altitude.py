class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        # 0번 지점 고도를 시작으로 두고, 뒤에는 각 구간의 고도 변화량을 이어붙임
        altitudes = [0] + gain

        # 1번 지점부터 마지막 지점까지 '이전 지점의 실제 고도 + 이번 구간 변화량'으로 갱신
        for i in range(1, len(altitudes)):
            altitudes[i] = altitudes[i - 1] + altitudes[i]

        # altitudes 에서 제일 큰 수 반환
        return max(altitudes)