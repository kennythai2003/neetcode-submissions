class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # inputs: 
        #   piles: array of piles, where each index is the number of bananas in the ith hour
        #   h: number of hours given to eat all the bananas

        # output (int):
        #   minimum integer 'k', such that you can eat all the bananas within 'h' hours

        # i choose banana per hour rate 'k'
        # i can choose any pile of bananas and eat 'k' bananas from that pile
        # if pile has less than k bananas, i can only eat that pile

        # find minimum eating rate...

        l, r = 1, max(piles)
        res = r
        while l <= r:
            rate = (l + r) // 2
            if self.hoursToEat(piles, rate) <= h:
                res = rate
                r = rate - 1
            # if the rate isn't good (need to try higher)
            elif self.hoursToEat(piles,rate) > h:
                l = rate + 1
        return res

    def hoursToEat(self, piles: List[int], rate: int) -> int:
        hours = 0
        for pile in piles:
            if pile % rate == 0:
                hours += pile // rate
            else:
                hours += (pile // rate) + 1
        return hours