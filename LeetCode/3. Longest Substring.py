class Solution(object):
    def lengthOfLongestSubstring(self, s):
        char_map = {}  # Stores the last seen index of characters
        max_length = 0
        start = 0      # Left pointer of our sliding window
        
        for end in range(len(s)):
            # If we see a character we've seen before AND it's inside our current window
            if s[end] in char_map and char_map[s[end]] >= start:
                # Move the start pointer to the right of the previous duplicate
                start = char_map[s[end]] + 1
            
            # Update the last seen position of the character
            char_map[s[end]] = end
            
            # Calculate the current window size and update max_length
            max_length = max(max_length, end - start + 1)
            
        return max_length
