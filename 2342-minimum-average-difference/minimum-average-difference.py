class Solution:
    def minimumAverageDifference(self, nums):
        n = len(nums)
        total_sum = sum(nums)
        left_sum = 0
        
        min_diff = float('inf')
        min_idx = 0
        
        for i in range(n):
            left_sum += nums[i]
            right_sum = total_sum - left_sum
            
            left_avg = left_sum // (i + 1)
            
            right_count = n - i - 1
            right_avg = right_sum // right_count if right_count > 0 else 0
            
            diff = abs(left_avg - right_avg)
            
            if diff < min_diff:
                min_diff = diff
                min_idx = i
                
        return min_idx