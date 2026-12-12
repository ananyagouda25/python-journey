## Program: You are given a large integer represented as an integer array digits, where each digits[i] is the ith digit of the integer. 
## The large integer does not contain any leading 0's. Increment the large integer by one and return the resulting array of digits.

# METHOD 1:
# Time Complexity: O(n)
# Space Complexity: O(n)

class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        a=[]
        d=0
        for i in digits:
            d=d*10+i
        d+=1
        while d!=0:
            n=d%10
            a.append(n)
            d//=10
        a.reverse()
        return a      

# METHOD 2: Optimised code
# Time Complexity: O(n)
# Space complexity: O(1)

class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        for i in range(len(digits)-1,-1,-1):
            if digits[i]<9:
                digits[i]+=1
                return digits
            digits[i]=0
        return [1]+digits
