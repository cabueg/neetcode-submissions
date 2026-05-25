class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for idx, num in enumerate(nums):
            print(num, idx)
            diff = target - num
            if diff in seen:
                return [seen[diff], idx]
            else:
                seen[num] = idx
        
        return []