class Solution:
    def validPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1

        def palindrome(l, r, can_miss):
            if l >= r:
                return True
            
            if s[l] == s[r]:
                return palindrome(l + 1, r - 1, can_miss)
            
            elif s[l] != s[r] and can_miss:
                return palindrome(l + 1, r, False) or palindrome(l, r - 1, False)
            
            else:
                return False
        
        return palindrome(l, r, True)
        


            
            