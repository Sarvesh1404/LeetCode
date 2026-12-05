from collections import Counter

class Solution:
    def frequencySort(self, s: str) -> str:

        count = Counter(s)

        result = sorted(count.keys(), key=lambda x: count[x], reverse=True)

        return ''.join(char * count[char] for char in result)