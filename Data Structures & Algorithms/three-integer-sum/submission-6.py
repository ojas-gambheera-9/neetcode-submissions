class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        res = set()
        n = len(nums)
        for i in range(n):
            d = {}
            for j in range(i+1, n):
                if nums[j] in d:
                    res.add((nums[i], nums[j], d[nums[j]]))
                d[0-(nums[i] + nums[j])] = nums[j]
        ans = []
        for r in res:
            ans.append(list(r))
        return ans