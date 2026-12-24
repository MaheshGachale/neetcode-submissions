class Solution:
    def maxArea(self, heights: List[int]) -> int:

        left = 0
    # left = 0

        right = len(heights) - 1
    # right = 9 - 1 = 8

        max_area = 0
    # max_area = 0

        while left < right:
        # 0 < 8 = True

            width = right - left
        # width = 8 - 0 = 8

            min_heights = min(heights[left], heights[right])
        # min(1, 7) = 1

            area = width * min_heights
        # area = 8 * 1 = 8

            max_area = max(max_area, area)
        # max(0, 8) = 8
        # max_area = 8

            if heights[left] < heights[right]:
            # 1 < 7 = True
            # Left line is shorter, so move left forward.

                left += 1
            # left = 1

            else:
                right -= 1

        return max_area