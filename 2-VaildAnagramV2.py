from typing import Counter

class Solution:
    def Anagram(self, s: str, t: str) -> bool:
        return Counter(s) == Counter(t)
