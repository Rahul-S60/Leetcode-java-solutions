class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x<0:
            return False
        fin=x
        n=0
        while x>0:
            pal=x%10
            x=x//10
            n=n*10+pal
        return n==fin
            
        