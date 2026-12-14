class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        num_set = set(nums)
        output = []
        
        for num in range(len(nums) + 1):
            if num not in num_set and num != 0:
                output.append(num)
        
        return output