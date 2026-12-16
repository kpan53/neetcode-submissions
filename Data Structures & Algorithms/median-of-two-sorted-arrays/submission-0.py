'''
How can we find the median of the two arrays without merging them together and then looking for the middle?
    Let's keep track of the total length of two arrays added together and also find the half way point for one of the array (binary search)
        Once we find the half way point, we have a good estimate of how large the left partion should be for one of the arrays
            WE come back to partitions again ---> There will be a left and right partition
            We can then use the half value again to figure out what the left partition of the other array should be

Time Complexity: O(log(min(n, m))) <--- Because we run binary search only on the smaller array
'''

class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2
        total = len(nums1) + len(nums2)
        half = total // 2

        if len(B) < len(A): # Here we just make sure that A less than B
            A, B = B, A # If it isn't we need to swtich the variables so that it is

        l, r = 0, len(A) - 1 # WE now start to perform Binary search onto the smaller array and start testing out what partiions work
        while True: # Since we are guaranteed a median we can just return out of the while loop when we find it
            i = (l + r) // 2 # Pointer for A
            j = half - i - 2 # Pointer for B ---> we subtrack two because there is one offset of one from i and also from j

            # Without the else statements, it could be true that the indicies are out of bounds (Ex: i < 0)
            Aleft = A[i]if i >= 0 else float("-infinity") # A's left partition ---> If i is less than 0 we set it to -infinity
            Aright = A[i + 1] if (i + 1) < len(A) else float("infinity")
            Bleft = B[j] if j >= 0 else float("-infinity") # B's left partition
            Bright = B[j + 1] if (j + 1) < len(B) else float("infinity")

            if Aleft <= Bright and Bleft <= Aright: #This means our left partition is correct
                #Now we have to consider when the partitions are odd vs. even
                if total %  2 == 1: 
                    return min(Aright, Bright)
                else:
                    return (max(Aleft, Bleft) + min(Aright, Bright)) / 2
            elif Aleft > Bright: # This means that our Aleft partition is too large and we need to reduce the parition size
                r = i - 1
            else:
                l = i + 1

        