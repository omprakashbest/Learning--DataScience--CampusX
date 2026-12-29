"""
-> Isomorphic Strings

Given two strings s and t, determine if they are isomorphic. 

Two strings s and t are Isomorphic if the characters in s can be replaced to get t.

All occurrences of a character must be replaced with another character while preserving the order of characters. No two characters 
may map to the same character, but a character may map to itself.

"""

class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        # Replacing one character at a time cannot change the string's length.
        if len(s) != len(t):
            return False

        mp1 = {}  # Maps each character in s to its match in t.
        mp2 = {}  # Maps each character in t back to its match in s.

        for i in range(len(s)):
            ch1 = s[i]
            ch2 = t[i]

            # The first check rejects a changed match (e.g., "aa" -> "ab").
            # The reverse check stops two characters sharing a match ("ab" -> "aa").
            if ((ch1 in mp1 and mp1[ch1] != ch2) or
                (ch2 in mp2 and mp2[ch2] != ch1)):
                return False

            # Save the pair in both directions to check later occurrences.
            mp1[ch1] = ch2
            mp2[ch2] = ch1

        return True
        
obj = Solution()
s, t = "egg", "add"
print(obj.isIsomorphic(s, t))
