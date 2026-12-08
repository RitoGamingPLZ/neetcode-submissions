class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen_char = dict()
        for c in s:
            seen_char[c] = seen_char.get(c, 0) + 1
        
        for c in t:
            if c not in seen_char: 
                return False

            seen_char[c] -= 1
            if seen_char[c] == 0:
                del seen_char[c]

        if seen_char:
            return False
        return True