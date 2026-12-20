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