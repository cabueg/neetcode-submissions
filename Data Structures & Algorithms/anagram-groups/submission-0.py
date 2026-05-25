class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        '''
        I didn't solve this myself. How does this work?

        if you sort the anagram, they will all end up as the same combination of characters
        eg: 'eat', 'tea', and 'ate' will all be sorted as 'aet'

        defaultdict is just a library included in python used to create dictionaries of a specific type.
        In this case we wanted a dictionary of string:list pairings, using the sorted string as the key to hold the list of answers
        
        Since it's a dictionary, all we need is just the values (being the lists) and wrap it in an array.
        '''
        
        res = defaultdict(list)

        for s in strs:
            print(s)
            sortedS = ''.join(sorted(s))
            print(sortedS)
            res[sortedS].append(s)
        return list(res.values())

