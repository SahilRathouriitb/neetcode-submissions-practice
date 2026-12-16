class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        output = len(t)
        ps = 0

        while ps < len(s):

            if s[ps] == t[0]:
                tt = 0
                ss = ps

                while  tt < len(t):

                    if ss == len(s):
                        break
                    if s[ss] == t[tt]:
                        tt += 1
                        ss += 1
                    else:
                        ss += 1
                if tt == len(t):
                    return 0 
                else:
                    output = min(output, len(t)-tt)
                    return output
            
            if abs((len(s)-ps)-len(t)) < output and output != len(t):
                return output
            
            ps += 1
        return output

        

        