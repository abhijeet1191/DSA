class Solution:
    def maximumWeight(self, intervals: List[List[int]]) -> List[int]:
        # Original index store karo
        arr = []
        for i, interval in enumerate(intervals):
            l, r, w = interval
            arr.append((l ,r, w, i))
        # Start ke according sort    
        arr.sort()
        n = len(arr)
        # Starts alag kar liye binary search ke liye
        starts = [x[0] for x in arr]
        from bisect import bisect_right
        from functools import lru_cache

        @lru_cache(None)
        def dp(i, count):
            # 4 intervals already le liye
            if count == 4 or i == n:
                return (0, ())
            skip_score, skip_indices = dp(i + 1, count)
            l, r, w, org_index = arr[i]
            # First interval j jiska start > r
            next_i = bisect_right(starts, r)
            next_score, next_indices = dp(next_i, count + 1)
            take_score = w + next_score
            take_indices = tuple(sorted((org_index,) + next_indices))
            

            # Better score
            if take_score > skip_score:
                return (take_score, take_indices)

            # Same score -> lexicographically smaller
            if take_score < skip_score:
                return (skip_score, skip_indices)

            if take_indices < skip_indices:
                return (take_score, take_indices)

            return (skip_score, skip_indices)

        score, answer = dp(0, 0)

        return list(answer)        
        