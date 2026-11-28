class Solution:
    def isValid(self, s):
        stack = []
        for i in s:
            if i == '(' or i == '{' or i == '[':
                stack.append(i)
            else:
                if not stack:
                    return False
                a = stack.pop()
                if (i == ')' and a != '(') or (i == '}' and a != '{') or (i == ']' and a != '['):
                    return False
        return len(stack) == 0
