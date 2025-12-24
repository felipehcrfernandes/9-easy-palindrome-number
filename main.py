class Solution:
    def nDigits(self, x:int) -> int:
        n_digits = 1
        while True:
            div = x/(10**n_digits)
            if int(div) == 0:
                break
            n_digits+=1
        return n_digits

    def isPalindrome(self, x: int) -> bool:
        n_digits = self.nDigits(x)
        d = []
        if x < 0:
            return False
        for i in range(n_digits):
            d.append(x % 10)
            x = int((x-d[i])/10)
        original = d.copy()
        d.reverse()      
        return original == d
    def isPalindrome_str(self, x: int) -> bool:
        s = str(x)
        return s[::-1]

                

            
    
        
        
        

S = Solution()
print(S.isPalindrome_str(456))
