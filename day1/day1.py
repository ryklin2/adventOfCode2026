from collections import Counter
import re
class Solution:
    nums = re.findall(r'\w+', open('inputday1.txt').read())
    def day1part1(self, nums: list[int]):
        c = {}
        for num in nums:
            c[num] += 1
        
        big3 = c(words).most_common(3)
        
        final = big3[0] * big3[1] *big3[2]
        print(final)
    
            