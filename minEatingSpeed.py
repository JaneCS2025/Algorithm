"""
Input: piles = [3,6,7,11], h = 8

Output: 4

Explanation:

At a speed of 4 bananas per hour, Koko takes 1, 2, 2, and 3 hours to finish the respective piles, totaling 8 hours.

Input: piles = [30,11,23,4,20], h = 5

Output: 30

Explanation:

Koko must finish each pile in exactly 1 hour, so her minimum eating speed must be 30 bananas per hour.

Output: 23

Explanation:

At a speed of 23 bananas per hour, Koko takes 2 hours for the first pile and 1 hour for each remaining pile, totaling 6 hours.

"""


def minEatingSpeed(piles, h):
    lo = 1
    hi = max(piles)

    while lo < hi:
        mid = (lo + hi)//2

        hours = 0
        for pile in piles:
            hours += (pile+mid-1)//mid
        
        if hours <= h:
            hi = mid
        else:
            lo = mid + 1

    return lo

print(minEatingSpeed([3,6,7,11], 8))
print(minEatingSpeed([30,11,23,4,20], 5))
print(minEatingSpeed([30,11,23,4,20], 6))