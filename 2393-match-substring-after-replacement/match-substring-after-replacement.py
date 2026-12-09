class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mp = {}
        for a, b in mappings:
            if a not in mp:
                mp[a] = set()
            mp[a].add(b)
        n = len(s)
        m = len(sub)
        for i in range(n - m + 1):
            flag = True
            for j in range(m):
                if s[i + j] != sub[j] and s[i + j] not in mp.get(sub[j], set()):
                    flag = False
                    break
            if flag:
                return True
        return False
