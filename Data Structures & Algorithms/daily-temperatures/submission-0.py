class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0]*len(temperatures)
        stack = []
        for i, t in enumerate(temperatures):
            while stack and stack[-1][0] < t:
                popped_element, popped_index = stack.pop()
                res[popped_index] = i - popped_index
            stack.append([t, i])
        return res