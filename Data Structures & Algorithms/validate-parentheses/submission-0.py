class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {
            ')': '(',
            ']': '[',
            '}': '{'
        }
        for x in s:
            if x in pairs:
                if not stack or stack.pop() != pairs[x]:
                    return False
            else:
                stack.append(x)
        return len(stack) == 0
