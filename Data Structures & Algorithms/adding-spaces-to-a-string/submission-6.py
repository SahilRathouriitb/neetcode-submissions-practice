class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:
        output = []
        i = 0
        for j in range(len(s)):
            
            if j != spaces[i]:
                output.append(s[j])

            elif j == spaces[i]:
                output.append(' ')
                output.append(s[j])
                i += 1
            
            if i == len(spaces):
                j += 1
                if j  < len(s):
                    while j < len(s):
                        output.append(s[j])
                        j += 1
                break


        return ''.join(output)