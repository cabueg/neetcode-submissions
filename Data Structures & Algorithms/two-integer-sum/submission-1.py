class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        diffMap = {}
        for i in range(len(nums)):
            difference = target - nums[i]

            if diffMap.get(nums[i]) != None:
                return [diffMap[nums[i]], i]
            else:
                diffMap[difference] = i
        
        return []