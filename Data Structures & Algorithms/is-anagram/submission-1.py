class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        alphabet = [0] * 26

        if len(s) != len(t):
            return False

        for i, j in zip(s, t): 
            alphabet[ord(i) - ord('a')] += 1
            alphabet[ord(j) - ord('a')] -= 1
        
        return all(x == 0 for x in alphabet)


        