class Solution:

    def encode(self, strs: List[str]) -> str:
        enc_str = ""
        for i in strs:
            enc_str = enc_str + i + "/*//*"
        return enc_str
    def decode(self, s: str) -> List[str]:
        dec_str = []
        n = len(s)
        l = 0
        for i in range(n):
            if s[i:i+5] == "/*//*":
                dec_str.append(s[l:i])
                l = i+5
                i = i+5
        return dec_str