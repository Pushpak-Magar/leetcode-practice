""" The string "PAYPALISHIRING" is written in a zigzag pattern on a given number of rows like this: (you may want to display this pattern in a fixed font for better legibility)

P   A   H   N
A P L S I I G
Y   I   R

And then read line by line: "PAHNAPLSIIGYIR"
Write the code that will take a string and make this conversion given a number of rows:
string convert(string s, int numRows);
 
Example 1:

Input: s = "PAYPALISHIRING", numRows = 3
Output: "PAHNAPLSIIGYIR"
Example 2:

Input: s = "PAYPALISHIRING", numRows = 4
Output: "PINALSIGYAHRPI"
Explanation:
P     I    N
A   L S  I G
Y A   H R
P     I
Example 3:

Input: s = "A", numRows = 1
Output: "A"

"""
 

class Solution(object):
    def convert(self, s, numRows):
        """
        :type s: str
        :type numRows: int
        :rtype: str
        """

        if numRows == 1 or numRows >= len(s):
            return s

        rows = [""] * numRows

        row = 0
        direction = 1

        for char in s:

            rows[row] += char

            if row == 0:
                direction = 1

            elif row == numRows - 1:
                direction = -1

            row += direction

        return "".join(rows)

s1 = Solution()

input1 = "PAYPALISHIRING"
input_rows = 3
answer = s1.convert(input1,input_rows)
print(answer)

input2 = "PAYPALISHIRING" 
input_rows2 = 4
answer2 = s1.convert(input2,input_rows2)
print(answer2)

input3 = "A" 
input_rows3 = 1
answer3 = s1.convert(input3,input_rows3)
print(answer3)


