class Solution:
    def isValid(self, s: str) -> bool:
        # O(n) where n is length of s

        chars: dict = {
            "(": ")",
            "{": "}",
            "[": "]"
        }

        stack: list = []
        for i in s:

            if i in chars.keys():
                # opening
                stack.append(i)
            elif len(stack) == 0 or i != chars[stack[-1]]:
                # closing when empty or close does not match open
                return False
            else:
                # closing
                stack.pop()
            
        if len(stack) == 0:
            return True

        return False