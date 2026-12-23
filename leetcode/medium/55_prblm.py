"""
-> Maximum Number of Vowels in a Substring of Given length 

Given a string s, and an integer k, return the maximum number of vowel letters in any substring of s with length k.

Vowel letters in English are 'a', 'e', 'i', 'o', and 'u'.

"""

class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = set('aeiou')  # Use a set for quick vowel checks.
        
        # Track the left edge, current vowel count, and best count so far.
        l, count , res = 0, 0, 0
        
        for r in range(len(s)):
            # Count the new character entering from the right if it's a vowel.
            if s[r] in vowels:
                count += 1
            
            # If the window exceeds k characters, drop the leftmost one.
            if r - l + 1 > k:
                if s[l] in vowels:
                    count -= 1
                l += 1

            # Before the first full window, adding characters can only increase
            # or preserve the count, so it's safe to update the best early.
            res = max(res, count)
        return res 
    
obj = Solution()
s = "abciiidef"
k = 3
print(obj.maxVowels(s, k)) 
        
