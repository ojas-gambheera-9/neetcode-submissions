class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 1:
            return False
        stack = []
        d = {'[' : ']', '(':')', '{':'}'}
        for i in s:
            if i == '(' or i == '[' or i == '{':
                stack.append(i)
            else:
                if len(stack) == 0:
                    return False
                temp = stack.pop()
                if d[temp] != i:
                    return False
        return len(stack) == 0