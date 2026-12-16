import json
class Solution:

    def encode(self, strs: List[str]) -> str:
        return json.dumps(strs)
        #return '\0x'.join(strs)

    def decode(self, s: str) -> List[str]:
        return json.loads(s)
        #return s.split('\0x')
