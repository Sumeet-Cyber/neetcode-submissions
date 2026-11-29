class Solution:
    def minWindow(self, s: str, t: str) -> str:
        start = l = 0
        ans = float('inf')

        d1 = defaultdict(int)
        for d in t:
            d1[d] += 1

        d2 = defaultdict(int)

        matched = 0
        required = len(d1)

        for r in range(len(s)):
            d2[s[r]] += 1

            if s[r] in d1 and d2[s[r]] == d1[s[r]]:
                matched += 1
            
            while matched == required:
                if r - l + 1 < ans:
                    ans = r - l + 1
                    start = l

                d2[s[l]] -= 1

                if s[l] in d1 and d2[s[l]] < d1[s[l]]:
                    matched -= 1
                
                l += 1

        return '' if ans == float('inf') else s[start:start+ans]