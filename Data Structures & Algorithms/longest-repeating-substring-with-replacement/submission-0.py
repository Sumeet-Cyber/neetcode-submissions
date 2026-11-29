class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mp = defaultdict(int)
        l = r = 0
        ans = 0
        def freq():
            return  max(mp.values()) if mp else 0
        while r < len(s):
            mp[s[r]] += 1
            while r-l + 1 - freq() > k:
                mp[s[l]] -= 1
                l += 1
            ans = max(ans, r-l+1)
            r += 1
        
        return ans