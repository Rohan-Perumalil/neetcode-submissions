class Solution:
    def countBits(self, n: int) -> List[int]:
        res = []
        for i in range(n + 1):
            res.append(self.countOnes(i))
        
        return res

    def countOnes(self, x):
        res = 0

        while x:
            if x & 1 == 1:
                res += 1
            
            x = x >> 1
        
        return res