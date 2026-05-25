class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        map = set(nums)

        print(map)
        ans = 0
        
        for num in map:
            count = 0
            if num-1 in map:
                continue
            
            count += 1
            curr = num + 1
            while(1):
                if curr in map:
                    count += 1
                    curr += 1
                else:
                    break

            ans = max(ans, count)
        return ans