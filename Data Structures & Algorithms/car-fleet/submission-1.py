class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = list(zip(position, speed))
        pair = sorted(pair, reverse = True)
        stack = []
        for i,j in pair:
            curr_val = (target - i) / j
            stack.append(curr_val)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        return len(stack)