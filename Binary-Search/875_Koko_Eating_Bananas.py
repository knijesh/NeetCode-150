"""
Koko loves to eat bananas. There are n piles of bananas, the ith pile has piles[i] bananas. The guards have gone and will come back in h hours.

Koko can decide her bananas-per-hour eating speed of k. Each hour, she chooses some pile of bananas and eats k bananas from that pile. 
If the pile has less than k bananas, she eats all of them instead and will not eat any more bananas during this hour.

Koko likes to eat slowly but still wants to finish eating all the bananas before the guards return.

Return the minimum integer k such that she can eat all the bananas within h hours.


Example 1:

Input: piles = [3,6,7,11], h = 8
Output: 4

Example 2:

Input: piles = [30,11,23,4,20], h = 5
Output: 30

Example 3:

Input: piles = [30,11,23,4,20], h = 6
Output: 23

Constraints:

    1 <= piles.length <= 104
    piles.length <= h <= 109
    1 <= piles[i] <= 109


"""

from typing import List
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        import math
        left = 1
        right = max(piles)
        res = right

        while left <= right :
            k = (left+right) // 2 # K is the eating speed here we are using mid as k
            eating_hours  = 0
            for p in piles:
                eating_hours += math.ceil(p/k) # p/k calculates the hours needed to eat pile p at speed k
            if eating_hours <= h:  #eating hours will always be less than or equal to h(total hours allowed).
                res = min(res,k) # The result is valid but now if we are trying to find a smaller k  that also satisfies the condition hence we check minimum
                right = k-1 
            if eating_hours > h : # If eating hours exceed h we need to increase the eating speed k
                left = k+1
        return res
            
