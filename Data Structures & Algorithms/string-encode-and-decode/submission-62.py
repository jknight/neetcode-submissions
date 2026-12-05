import base64
import json


class Solution:
    delim = '\x1f'
    null = '\x00'
    def encode(self, strs: List[str]) -> str:
        if(len(strs) == 0): return '' 
        out = ""
        for i in strs:
            if i == "":
                out = out + self.null + self.delim
            else:
                out = out + i + self.delim
        out = out[:-1] 
        return out

    def decode(self, s: str) -> List[str]:
        if s == "": return []
        out = []
        parts = s.split(self.delim)
        for i in parts:
            out.append("" if i == self.null else i)
        return out