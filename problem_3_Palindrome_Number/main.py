'''
Palindrome Number
Given an integer x, return true if x is a palindrome, and false otherwise.
'''
class Solution(object):
    def isPalindrome(self, x,): #x = 121
        while x is None or x < 0:
            return False
        
        s = str(x) #converted an integer to a string
        start = 0
        end  = len(s)-1
        
        while start < end:
            if s[start] != s[end]:
                return False
            else:
                start = start + 1
                end  = end - 1
                
        return True  
    

        """
        :type x: int
        :rtype: bool
        """