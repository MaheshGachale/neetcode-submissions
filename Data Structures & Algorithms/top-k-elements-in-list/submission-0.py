from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frq = Counter(nums)
        # Counter({3: 3, 2: 2, 1: 1})
        most_common = frq.most_common(k)
        # [(3, 3), (2, 2)]
        result =[num for num, fr in most_common]
        return result
        # [3, 2]