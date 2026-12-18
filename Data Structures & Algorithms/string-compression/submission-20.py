class Solution:
    def compress(self, chars) -> int:
        output = []
        p = 0
        k = 0
    
        while k < len(chars):

            if k + 1 < len(chars) and chars[k] != chars[k+1]:
                    output.append(chars[k])
                    chars[p] = chars[k]
                    p += 1
            
            elif k+1 < len(chars) and chars[k] == chars[k+1]:
                count = 1
                output.append(chars[k])
                chars[p] = chars[k]
                p += 1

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
                    chars[p] = j
                    p += 1

            elif k + 1 == len(chars):
                output.append(chars[k])
                chars[p] = chars[k]
                p += 1
            
            k += 1
        
        

        return len(output)
