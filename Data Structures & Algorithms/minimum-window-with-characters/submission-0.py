class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""
        count = {}
        for x in t:
            count[x] = count.get(x, 0) + 1
        left = 0
        missing = len(t)
        start = 0
        min_len = float("inf")
        for right in range(len(s)):
            x = s[right]
            if count.get(x, 0) > 0:
                missing -= 1
            count[x] = count.get(x, 0) - 1
            while missing == 0:
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    start = left
                y = s[left]
                count[y] = count.get(y, 0) + 1
                if count[y] > 0:
                    missing += 1
                left += 1
        if min_len == float("inf"):
            return ""
        return s[start:start + min_len]
