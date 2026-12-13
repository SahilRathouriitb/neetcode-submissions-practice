class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:

        pa = 0
        pw = 0
        num_match = {'1','2','3','4','5','6','7','8','9','0'}

        while pa < len(abbr) and pw < len(word):

            if abbr[pa] not in num_match:

                if abbr[pa] != word[pw]:
                    return False
                pa += 1
                pw += 1
                continue

            else:
                if int(abbr[pa]) == 0:
                    return False
                val = 1
                num = 0 
                while abbr[pa] in num_match:
                    num = num *val + int(abbr[pa])
                    val = val * 10
                    pa += 1
                    if pa == len(abbr):
                        break
                    
                    
                print(num)
                pw = pw + num
                print(pa, pw)

                if pw > len(word):
                    return False
            
            if (pa == len(abbr)-1 and pw != len(word)-1) or (pa != len(abbr)-1 and pw == len(word)-1):
                print('ok')
                return False
        return True

               
                    
            