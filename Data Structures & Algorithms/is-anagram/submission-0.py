class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count1 = Counter(char.lower() for char in s if char.isalpha())
        count2 = Counter(char.lower() for char in t if char.isalpha())
        if count1 == count2:
            return True
        else:
            return False
