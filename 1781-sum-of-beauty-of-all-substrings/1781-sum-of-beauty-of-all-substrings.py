class Solution:
    def beautySum(self, s: str) -> int:
        total = 0
        n = len(s)
        for i in range(n):

            freq = [0] * 26
            for j in range(i, n):

                freq[ord(s[j]) - ord('a')] += 1

                max_freq = 0
                min_freq = float('inf')
                for f in freq:

                    if f > 0:
                        max_freq = max(max_freq, f)
                        min_freq = min(min_freq, f)

                total += max_freq - min_freq

        return total        
