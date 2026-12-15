class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 1:
            return False
        stack = []
        d = {'[' : ']', '(':')', '{':'}'}
        for i in s:
            if i in d:
                stack.append(i)
            else:
                if not stack:
                    return False
                temp = stack.pop()
                if d[temp] != i:
                    return False
        return len(stack) == 0