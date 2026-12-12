class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        seen ={')':'(',']':'[','}':'{'}

        for ch in s:
            if ch in seen:
                if stack and stack[-1] == seen[ch]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(ch)
        return True if not stack else False