class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        output = []

        for num in range(len(nums) + 1):
            if num not in nums and num != 0:
                output.append(num)
        
        return output