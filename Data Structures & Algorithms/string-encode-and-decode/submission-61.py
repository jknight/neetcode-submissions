import base64
import json


class Solution:
    delim = '\x1f'
    def encode(self, strs: List[str]) -> str:
        if(len(strs) == 0): return '' 
        out = ""
        for i in strs:
            if i == "":
                out = out + '\x00' + self.delim
            else:
                out = out + i + self.delim
        out = out[:-1] 
        print("out is>", out, "<")
        return out

    def decode(self, s: str) -> List[str]:
        if s == "": return []
        out = []
        parts = s.split(self.delim)
        print("parts are ", parts)
        for i in parts:
            out.append("" if i == '\x00' else i )
        print("-->", out)

        return out