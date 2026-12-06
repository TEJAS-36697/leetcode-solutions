class Solution:

    _T = [0] * (1 << 16)
    for _i in range(1, 1 << 16):
        _T[_i] = _T[_i >> 1] + (_i & 1)

    def hammingWeight(self, n: int) -> int:
        T = self._T
        return T[n & 0xFFFF] + T[n >> 16]    