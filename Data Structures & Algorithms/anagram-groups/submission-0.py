class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups={}
        for x in range (len(strs)):
            new = strs[x]
            count = tuple(sorted(Counter(new).items()))
            if count not in groups:
                groups[count]=[new]
            else:
                groups[count].append(new)
        return list(groups.values())