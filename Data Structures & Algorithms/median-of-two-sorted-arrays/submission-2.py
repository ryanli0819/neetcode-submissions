class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        #define the arrs
        A, B = nums1 ,nums2
        
        # Find the shortest arr using len()
        if len(B) < len(A):
            A, B = B, A

        # Find the len of arr to manipulate middle
        total = len(A) + len(B)
        half = total // 2

        # Two pointers set up for shorter arr
        l, r = 0, len(A)-1

        # While conditions to see if the arr is sorted in order.
        while True:
            i = l + (r-l) // 2
            j = half - i - 2

            #compute the places for Aleft, right, Bleft, right.
            Aleft = A[i] if i >=0 else float("-infinity")
            Aright = A[i+1] if (i+1) < len(A) else float("infinity")
            Bleft = B[j] if j >=0 else float("-infinity")
            Bright = B[j+1] if (j+1) < len(B) else float("infinity")
            
            #arr is sorted
            if Aleft <= Bright and Bleft <= Aright:
                #if length of arr is odd, take the first next num after middle, which is the min of AR and BR
                if total % 2:
                    return min(Aright, Bright)
                else:
                    return (min(Aright, Bright)+max(Aleft,Bleft)) / 2
            elif Aleft > Bright:
                r = i-1
            else:
                l = i+1






        #