class Solution:

  def maxVowels(self, s: str, k: int) -> int:
    # 모음 판별을 빠르게 하기 위해 집합(set)으로 정의 (탐색 시간 복잡도 O(1))
    vowels = {"a", "e", "i", "o", "u"}

    # 1. 첫 번째 윈도우(인덱스 0 ~ k-1, 길이 k) 안의 모음 개수를 먼저 구함
    current_count = sum(1 for ch in s[:k] if ch in vowels)
    max_count = current_count

    # 2. 인덱스 k부터 끝까지 한 칸씩 오른쪽으로 윈도우 이동
    for i in range(k, len(s)):
      # 새로 윈도우 오른쪽 끝에 들어오는 문자 s[i]가 모음이면 +1
      if s[i] in vowels:
        current_count += 1

      # 윈도우 왼쪽 끝에서 빠져나가는 문자 s[i - k]가 모음이었으면 -1
      if s[i - k] in vowels:
        current_count -= 1

      # 현재 윈도우의 모음 개수로 최댓값 갱신
      if current_count > max_count:
        max_count = current_count

      # 한 윈도우에 들어갈 수 있는 최대 모음 개수는 k를 넘을 수 없으므로 조기 종료 가능
      if max_count == k:
        return k

    return max_count