class Solution:
    def validPalindrome(self, s: str) -> bool:

        def palindrome(l, r):
            while l < r:
                if s[l] != s[r]:
                    return False
                else:
                    l += 1
                    r -= 1
            return True
            
        l, r = 0, len(s) - 1

        while l < r:
            if s[l] != s[r]:
                # try to see if deleting a character gives a palindrome still
                return palindrome(l + 1, r) or palindrome(l, r - 1)
            else:
                # characters match move inward
                l += 1
                r -= 1
        
        return True

            
            