class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {}
        l = 0
        longest = 0
        max_freq = 0
        for r, ch in enumerate(s):
            counts[ch] = counts.get(ch, 0) + 1
            max_freq = max(max_freq, counts[ch])
            while r - l + 1 - max_freq > k:
                counts[s[l]] -= 1
                l += 1
            longest = max(longest, r - l + 1)
        return longest

#notes: I need to remember to use the max function instead of if statements. Also remember the sliding window pattern so that I can reduce runtime.
#master of concepts: 6/10