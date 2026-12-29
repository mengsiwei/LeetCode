# Last updated: 12/29/2026, 2:26:15 PM
class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int
        """
        hashmap = {}
        
        for i in range(len(s)):
            if s[i] in hashmap:
                hashmap[s[i]] += 1
            else:
                hashmap[s[i]] = 1
        
        for i in range(len(s)):
            if hashmap[s[i]] == 1:
                return i
        
        return -1