class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        for i in strs:
            s += str(len(i)) + "*" + i
        return s
    def decode(self, s: str) -> List[str]:
        l = i = 0
        ans = []
        while i < len(s):
            while i < len(s) and s[i] != "*":
                i += 1
            if i < len(s):
                length = int(s[l:i])
                ans.append(s[i + 1:i + 1 + length])
                i = i + 1 + length
                l = i
        return ans