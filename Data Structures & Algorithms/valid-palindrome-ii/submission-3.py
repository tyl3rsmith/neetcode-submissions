class Solution:
    def validPalindrome(self, s: str) -> bool:
        # two pointers
        # we continue shrinking in while its a palindrome
        # if the characters at both ends dont match we need to delete one
        # either delete the left or the right one and see if the remainder
        # is a palindrome

        def is_palindrome(l, r):
            while l < r:
                if s[l] != s[r]:
                    return False
                else:
                    l += 1
                    r -= 1
            return True

        l, r = 0, len(s) - 1

        while l < r:
            if s[l] == s[r]:
                l += 1
                r -= 1
            else:
                delete_left = is_palindrome(l + 1, r)
                delete_right = is_palindrome(l, r - 1)

                return delete_left or delete_right

        return True

