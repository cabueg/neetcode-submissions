class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # we have two hashmaps, one for each string to keep count of each usage of letter (space: O(2n) )
        # we iterate through strings to add to the hashmap (Time: O(2n))
        # we then compare the hashmaps to make sure they are completely equal (Time: O(n) )

        if len(s) != len(t):
            return False

        seenS = {}
        seenT = {}    

        for char in s:
            if char in seenS:
                seenS[char] += 1
            else:
                seenS[char] = 1
        
        for char in t:
            if char in seenT:
                seenT[char] += 1
            else:
                seenT[char] = 1

        for char in seenS:
            if (char not in seenS or char not in seenT) or seenS[char] != seenT[char]:
                return False

        return True
        