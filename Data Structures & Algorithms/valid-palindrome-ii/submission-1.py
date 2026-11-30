class Solution:
    def validPalindrome(self, s: str) -> bool:
        def rec(lo, hi, can_miss):
            if lo>=hi:
                return True
            if s[lo]==s[hi]:
                return rec(lo+1, hi-1, can_miss)
            if not can_miss:
                return False
            return rec(lo+1, hi, False) or rec(lo,hi-1, False)
        
        return rec(0, len(s)-1, True)