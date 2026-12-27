class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        MIN_Value = -2147483648
        Max_Value = 2147483647
        
        # Determine sign and work with absolute value
        sign = -1 if x < 0 else 1
        x = abs(x)
        
        rev = 0
        while x != 0:
            pop = x % 10
            x //= 10 
            
            # Environment pre-overflow check (Simulating 32-bit constraint limits)
            if rev > Max_Value // 10 or (rev == Max_Value // 10 and pop > 7):
                return 0
                
            rev = rev * 10 + pop
            
        return sign * rev

# Verification Test
sol = Solution()
print(sol.reverse(123))   # Output: 321
print(sol.reverse(-123))  # Output: -321
print(sol.reverse(120))   # Output: 21
