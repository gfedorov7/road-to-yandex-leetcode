class Solution:
    def isValid(self, s: str) -> bool:
        opens = {"(": ")", "{": "}", "[": "]"}

        if len(s) == 1:
            return False

        stack = []
        for symbol in s:
            if symbol in opens:
                stack.append(symbol)
            else:
                if len(stack) == 0:
                    return False
                last = stack.pop()
                if opens[last] != symbol:
                    return False

        return stack == []
