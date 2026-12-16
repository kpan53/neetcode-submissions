class Solution:
    '''
    min(left, right) - height[i] ---> Gives us the maximum amount of water we can hold at height[i]
        where left is the max left and right is the max right from i
        if min(left, right) < height[i] then we know we can trap 0 water at that position
    
    TWO SOLUTIONS:
        First Solution ---> Time Complexity: O(n), Space Complexity: O(n)
            We store the calculation of maxHeights at each position into an array so that we don't have to keep checking
                We can do this by calculating maxLeft first at each spot, then maxRight at each spot, and then use those to create
                    minArray that holds the minimum of maxLeft and maxRight for index i
        Second Solution ---> Time Complexity: O(n), Space Complexity: O(1)
            We once again create two pointers, a left and a right (left starts at the beginning and right starts at the end)
            We then create two variables maxLeft and maxRight that keeps track of maxLeft and maxRight respectively SO FAR
            How do we know what pointer to shift?
                We shift whichever has the lower value between maxLeft and maxRight
                Why do we not need to know about the higher value?
                    Because of the bottleneck that we are always choosing the minimum value between maxLeft and maxRight
                        either or could be much higher than the other but it won't matter because we'd be choosing the lesser value anyways
    '''
    def trap(self, height: List[int]) -> int:

        if not height: return 0

        left, right = 0, len(height) - 1
        leftMax , rightMax = height[left], height[right]
        result = 0

        while left < right:
            if leftMax < rightMax:
                left += 1
                leftMax = max(leftMax, height[left])
                result += leftMax - height[left] # WE don't check if this is negative because we update leftMax beforehand
            else:
                right -= 1
                rightMax = max(rightMax, height[right])
                result += rightMax - height[right]
        
        return result

