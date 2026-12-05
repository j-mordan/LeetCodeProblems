class Solution:
    def isValid(self, s: str) -> bool:
        i = len(s)
        while i > 0:
            i -= 1
            if s[i] == '(':
                if i + 1 < len(s) and s[i+1] == ')':
                    s = s[0:i] + s[i+2:]
                else:
                    return False
            elif s[i] == '[':
                if i + 1 < len(s) and s[i+1] == ']':
                    s = s[0:i] + s[i+2:]
                else:
                    return False
            elif s[i] == '{':
                if i + 1 < len(s) and s[i+1] == '}':
                    s = s[0:i] + s[i+2:]
                else:
                    return False
        if not s:
            return True
        return False

#notes: remember to traverse lists backwards when removing elements or else bad things happen. Additionally, whenever there is a problem involving matching pairs, or especially successive massing pairs that can be popped of the end of a stack easily, I should think stack.
#mastery of concept: 5/10 (the code works but there is a more efficient solution using a stack)