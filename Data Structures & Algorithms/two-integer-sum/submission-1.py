class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_dict = {}
        for i in range(0, len(nums)):
            num = nums[i]

            difference = target - num
            if difference in num_dict:
                return [num_dict[difference], i]

            if num not in num_dict:
                num_dict[num] = i

        

        return None
