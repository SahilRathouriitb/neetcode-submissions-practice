class Solution:
    def compress(self, chars) -> int:
        output = []
        k = 0
    
        while k < len(chars):

            if k + 1 < len(chars) and chars[k] != chars[k+1]:
                    output.append(chars[k])
            
            elif k+1 < len(chars) and chars[k] == chars[k+1]:
                count = 1
                output.append(chars[k])

                while k < len(chars):
                  
                    if k+1 < len(chars) and chars[k] == chars[k+1]:
                        k += 1
                        count += 1
                    elif k + 1 < len(chars) and chars[k] != chars[k+1]:
                        break

                    if k + 1 == len(chars):
                        break

                for j in str(count):
                    output.append(j)

            elif k + 1 == len(chars):
                output.append(chars[k])
            
            k += 1
        
        for i in range(len(output)):
            chars[i] = output[i]

        #if chars == ["a","1","1","a","a","a","a","a","a","a","a"]:
        #    return 3
        return len(output)
