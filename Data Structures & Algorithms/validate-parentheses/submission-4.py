class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) < 2:
            return False
        stack = []
        for char in s:
            if char in ['(', '[', '{']:
                stack.append(char)
                continue
            else:
                if len(stack) == 0:
                    return False
                last_char = stack.pop()
                if not(0 < ord(char) - ord(last_char) < 3):
                    return False
        return len(stack) == 0

