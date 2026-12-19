class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        result=[]
        depth=0
        for char in s:
            if char == "(" and depth>0:
                result.append(char)
            if char == "(":
                depth+=1
            else:
                depth-=1
                if depth>0:
                    result.append(char)
        return "".join(result)