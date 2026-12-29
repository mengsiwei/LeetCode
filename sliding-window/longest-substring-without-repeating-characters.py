class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        # hashmap = {'a': 0, 'b': 1}

        ans = 0
        hashmap = {}
        i = 0
        max_length = 0
        for j in range(len(s)):
            if s[j] in hashmap and hashmap[s[j]] >= i:
                i = hashmap[s[j]] + 1
            hashmap[s[j]] = j
            
            max_length = max(max_length, j - i + 1)
            
        return max_length