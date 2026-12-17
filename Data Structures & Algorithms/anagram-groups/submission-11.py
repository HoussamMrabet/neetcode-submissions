class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sublists = defaultdict(list)
        for item in strs:
            sublists[tuple(sorted(item))].append(item)
        
        anagrams = list(sublists.values())

        return anagrams