class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        # 현재 지점의 고도
        current_altitude = 0 
        # 지금까지 지나온 지점 중 최고 고도
        highest_altitude = 0

        for change in gain:
            # 이전 고도에 이번 구간 변화량을 더해 현재 지점의 고도 계산
            current_altitude += change
            # 새로 도달한 고도가 기존 최고 고도보다 높으면 갱신
            highest_altitude = max(highest_altitude, current_altitude)
            
        return highest_altitude