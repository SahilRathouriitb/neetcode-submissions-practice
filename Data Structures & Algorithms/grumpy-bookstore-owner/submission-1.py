class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        
        base_sat = 0

        for i in range(len(customers)):
            if grumpy[i] == 0:
                base_sat += customers[i]

        sat = base_sat
        ml = 0
        mh = minutes-1
        

        for k in range(0, minutes):
            if grumpy[k] == 1:
                sat += customers[k]

        output = sat
        # window has already been applied in the first section
        while mh < len(customers)-1:

            if grumpy[ml] == 1:
                sat -= customers[ml]

            if grumpy[mh+1] == 1:
                sat += customers[mh+1]

            output = max(output, sat)
            mh += 1
            ml += 1
        return output


        

