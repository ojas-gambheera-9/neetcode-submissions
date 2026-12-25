class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        res = []
        n = len(nums)
        for i in range(n):
            d = {}
            for j in range(i+1, n):
                if nums[j] in d:
                    if [nums[i], nums[j], d[nums[j]]] not in res:
                        res.append([nums[i], nums[j], d[nums[j]]])
                d[0-(nums[i] + nums[j])] = nums[j]
        return res