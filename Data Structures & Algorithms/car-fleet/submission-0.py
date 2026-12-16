'''
If you think about it in terms of a graph
    The x-axis is the speed and the y-axis is the time
    The position would basically be the y-intercept while the speed would represent the slope
        So if we calculate the intersection points between two points, we would know whether or not the cars meet up before the target mark
            Another method though thats slightly more intuitive in code is to calculate when the cars will reach the target destination
                If we had two cars one much further ahead than the other, but the one in the back makes it to the target destination before the much further ahead one
                    or at the same time, then we know that they intersect before at some point and should become a car fleet
            

Think of going through the array in sorted order
    This makes sense to do because the order of the cars can never change since we know that one car can not pass any car in front of it
    We make this check from right to left because there is chance that is we do it from left to right we won't know whether or not a car ahead of us will collide with
        something ahead of it. So to avoid this we start with the first car and then by design we'll know the correct speeds

The length of our stack will represent how many fleets we have because we pop any cars that collide while going through all the cars in reverse order (once sorted)

Space Complexity: O(nlogn) ---> Going through the cars is big O(n) but we have to sort the inputs based on position which causes time complexity to be O(nlogn)
Time Complexity: O(n) creating an array and a stack 
'''


class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = [[p, s] for p , s in zip(position, speed)] # .zip() ---> iterates through both, position and speed arrays at the same time
        stack = []
        
        for p, s in sorted(pair)[::-1]: # Reverse sorted order
            stack.append((target - p) / s) # This is how much time it takes for the current position to reach the target position
            if len(stack) >= 2 and stack[-1] <= stack[-2]: # If the second car makes it in a time less than the first car, then this is a collision
                stack.pop()

        return len(stack)
