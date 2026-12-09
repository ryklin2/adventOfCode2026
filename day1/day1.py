from collections import Counter
import re
from pathlib import Path
class Solution:
    with open(Path(__file__).parent / 'inputday1.txt') as f:
        nums = [int(x) for x in re.findall(r'\d+', f.read())]
    def day1part1(self, nums: list[int]):
        c = Counter(nums)
 
        big3 = c.most_common()
        
        #swap in this line for part a
        ### final = big3[0][0] * big3[1][0] * big3[2][0]
        final = big3[-1][0] * big3[-2][0] * big3[-3][0]
        print(final)
    
if __name__ == "__main__":
    sol = Solution()
    sol.day1part1(sol.nums)