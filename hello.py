## Given a string, find the longest substring without repeating characters.
##Requirements
# Time Complexity: O(n)
# Do not use nested loops that make the solution O(n²).
# Return both the substring and its length.
def longest_substring_without_repeating_characters(s):
    char_index_map = {}
    longest_substring = ""
    start = 0

    for end in range(len(s)):
        current_char = s[end]

        if current_char in char_index_map and char_index_map[current_char] >= start:
            start = char_index_map[current_char] + 1

        char_index_map[current_char] = end
        current_substring = s[start:end + 1]

        if len(current_substring) > len(longest_substring):
            longest_substring = current_substring

    return longest_substring, len(longest_substring)
