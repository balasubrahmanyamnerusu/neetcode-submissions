class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left=0
        right=len(heights)-1
        max_water = 0
        while left<right:
            new_water = min(heights[left],heights[right])*(right-left)
            if max_water<new_water:
                max_water = new_water
            if heights[left]<heights[right]:
                left+=1
            else:
                right-=1
        return max_water
        