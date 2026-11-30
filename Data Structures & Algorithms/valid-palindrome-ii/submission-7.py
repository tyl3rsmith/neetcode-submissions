class Solution:
    def validPalindrome(self, s: str) -> bool:
        # two pointers
        # we continue shrinking in while its a palindrome
        # if the characters at both ends dont match we need to delete one
        # either delete the left or the right one and see if the remainder
        # is a palindrome

        def palindrome(l, r, can_miss):
            if l >= r:
                return True

            if s[l] == s[r]:
                return palindrome(l + 1, r - 1, can_miss)
            
            if can_miss:
                delete_left = palindrome(l + 1, r, False)
                delete_right = palindrome(l, r - 1, False)

                return delete_left or delete_right
            return False
        
        return palindrome(0, len(s) - 1, True)
