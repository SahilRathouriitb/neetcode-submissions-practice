class Solution:
    def removeStars(self, s: str) -> str:
        output = []
        for i in s:
            if i != '*':
                output.append(i)
            else:
                output.pop()

        return "".join(output)
        
