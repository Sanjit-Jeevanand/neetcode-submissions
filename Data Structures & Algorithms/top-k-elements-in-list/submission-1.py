class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = defaultdict(int)
        for i in nums:
            d[i] += 1
        d = dict(sorted(d.items(), key=lambda item: item[1], reverse=True))
        ans = []
        for i in d:
            if k > 0:
                ans.append(i)
                k -= 1
        return ans
