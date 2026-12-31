"""
-> Reverse Prefix of Word

Given a 0-indexed string word and a character ch, reverse the segment of word that starts at index 0 and ends at the index of the 
first occurrence of ch (inclusive). if the character ch does not exist in word, do nothing.

    • For Example: if word = "abcdefd" and ch = "d", then you should reverse the segment that starts at 0 and ends at 3 (inclusive). 
    The resulting string will be "dcbaefd".

Return the resulting string.

"""

class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        
        index = word.find(ch)
        
        if index == -1:
            return word
        
        prefix = word[:index + 1]
        remaining = word[index + 1:]
        
        return prefix[::-1] + remaining
    
obj = Solution()
word = "abcdefd"
ch = 'd'
print(obj.reversePrefix(word, ch))
