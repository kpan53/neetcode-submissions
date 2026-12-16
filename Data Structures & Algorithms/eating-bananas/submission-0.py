'''
We are basically figuring out the slowest rate we can eat all of the bananas in "piles" in the allocated amount of time "h" (minimum integer "k")

Given that Koko can not eat more than one pile in any given hour, we come to the condition that len(piles) <= h
    This is because each pile will take a minimum of 1 hour, and if we don't have 1 hour for each slot, there is no speed that'll help us finish the food in time

Brute Force Logic:
    "k" refers to the speed that Koko eats "piles"
        We know that "k", at minimum, can be 1 banana per hour ---> Eating 0 or negative bananas wouldn't make sense
        WE know the "k", at maximum, would be the max value within "piles" ---> You can only eat one pile an hour anyways so having speeds greater than
            the max value of "piles" would just mean you're eating too fast for no reason
        So we come to the conclusion that 1 <= k <= max(piles)
    Time Complexity: O(max(piles)* len(piles)) ---> "k" can be at max (max(piles)) and we'd maybe have to go through "piles" "k" times if "k" does turn out to be max(piles)
    
Binary Search Logic:
    Now that we know that 1 <= k <= max(piles)
        Instead of trying each "k" value, we can just do binary search 
            This beings the time complexity from O(max(piles)* len(piles)) to ---> O(log(max(piles))* len(piles))
    When performing the binary search, just because you found a k value that allows you to eat the piles in less than h time
        doesn't mean that is the solution just yet
        There is a chance that there is still a k value thats less than the current k value that still fits our conditions
            So we must continue doing binary search until left > right so that we know we've tested all possible k value
        How do we know which direction to move the left or right pointer?
            If we find a k that lets us eat the piles in less than h amount of time, we want to check the earlier numbers of the array (so we move the right pointer to mid)
            If the k doesn't let us eat all of the piles in the alloted time, that means k is too small and we need to move the left pointer to mid (try higher k values)


'''

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1 , max(piles)

        result = r # This is setting result to the max value that it possibly could be and then below we figure out what the minimum value of it can be

        while l <= r:
            k = (l + r) // 2
            hours = 0
            for p in piles:
                # "math.ceil()" rounds up division instead of the default behavior of rounding down
                hours += math.ceil(p / k) # This finds the number of hours it would take to eat one pile from piles depending on our current "k" speed
            
            if hours <= h:
                result = min(result, k) # We've found a speed that lets us eat all of the piles in less than h, so now we test smaller numbers by moving the right pointer
                r = k - 1
            else:
                l = k + 1
            
        return result


        