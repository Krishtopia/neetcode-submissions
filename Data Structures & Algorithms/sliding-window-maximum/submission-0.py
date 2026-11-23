from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        output = []
        q = deque()

        for i in range(len(nums)):

            # remove elements outside the current window
            while q and q[0] <= i - k:
                q.popleft()

            # remove smaller or equal elements from the back
            while q and nums[q[-1]] <= nums[i]:
                q.pop()

            q.append(i)

            # record the maximum once the window is complete
            if i >= k - 1:
                output.append(nums[q[0]])

        return output