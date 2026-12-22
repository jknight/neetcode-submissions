class Solution:
    def reverseBits(self, n: int) -> int:
        bits = bin(n)[2:]        # Convert
        bits = bits.zfill(32)    # Pad
        bits = bits[::-1]        # Reverse
        return int(bits, 2)      # Convert back