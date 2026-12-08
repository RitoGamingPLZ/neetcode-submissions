class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen_char = defaultdict(int)
        for c in s:
            seen_char[c] += 1
        
        for c in t:
            seen_char[c] -= 1
            if seen_char[c] < 0:
                return False

        for key, count in seen_char.items():
            if count != 0:
                return False
        return True