class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        summ = 0
        fin = x
        
        while x > 0:
            y = x % 10
            summ += y
            x //= 10
            
        if fin % summ == 0:
            return summ
        else:
            return -1
