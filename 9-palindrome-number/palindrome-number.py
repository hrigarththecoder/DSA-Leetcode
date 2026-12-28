class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        a=str(x)
        rev=a[::-1]
        if rev==a:
            return True
        else:
            return False