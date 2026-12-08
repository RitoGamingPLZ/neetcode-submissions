class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Map hash key directly to group list for O(1) lookup
        key_to_group = defaultdict(list)

        def hashfn(word: str):
            cnt = [0] * 26
            for c in word:
                cnt[ord(c) - ord('a')] += 1
            return tuple(cnt)

        for word in strs:
            key = hashfn(word)
            key_to_group[key].append(word)
            
        return list(key_to_group.values())