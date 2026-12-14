"""
Arrays & Strings: two-pointer and sliding-window patterns.

These two techniques solve the vast majority of "easy/medium" array and
string interview questions in O(n) or O(n log n) time instead of the
naive O(n^2) brute force. Learn to recognize when to reach for each one.
"""


def reverse_string_in_place(chars):
    """Two-pointer: swap from both ends moving inward. O(n) time, O(1) extra space."""
    left, right = 0, len(chars) - 1
    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1
    return chars


def is_palindrome(s):
    """Two-pointer: compare characters from both ends, skipping non-alphanumerics.
    O(n) time, O(1) extra space (ignoring the cleaned string itself).
    """
    cleaned = [c.lower() for c in s if c.isalnum()]
    left, right = 0, len(cleaned) - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True


def find_duplicates(nums):
    """Hash-set approach: O(n) time, O(n) space.
    Alternative for a fixed small range would be a counting array, but a set
    is the general-purpose interview answer.
    """
    seen = set()
    duplicates = set()
    for num in nums:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)
    return duplicates


def two_sum(nums, target):
    """Classic: for each number, check if (target - number) was already seen.
    O(n) time, O(n) space — beats the O(n^2) brute force pair check.
    """
    seen = {}  # value -> index
    for index, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return (seen[complement], index)
        seen[value] = index
    return None


def max_subarray_sum(nums):
    """Kadane's algorithm: running sum, reset to 0 whenever it goes negative.
    O(n) time, O(1) space. Classic "maximum subarray" (Leetcode 53) solution.
    """
    best_sum = nums[0]
    current_sum = nums[0]
    for num in nums[1:]:
        # Either extend the previous subarray or start fresh at this element.
        current_sum = max(num, current_sum + num)
        best_sum = max(best_sum, current_sum)
    return best_sum


def max_sum_subarray_of_size_k(nums, k):
    """Sliding window: maintain a running sum for a window of fixed size k,
    add the new element and remove the one that fell out of the window.
    O(n) time instead of O(n*k) if you re-summed every window from scratch.
    """
    if len(nums) < k:
        raise ValueError("Array is smaller than window size k")

    window_sum = sum(nums[:k])
    best_sum = window_sum
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]
        best_sum = max(best_sum, window_sum)
    return best_sum


def longest_substring_without_repeats(s):
    """Sliding window with a set: expand right pointer, shrink left pointer
    whenever a repeat is found. O(n) time, O(min(n, alphabet size)) space.
    """
    seen = set()
    left = 0
    longest = 0
    for right, char in enumerate(s):
        while char in seen:
            seen.remove(s[left])
            left += 1
        seen.add(char)
        longest = max(longest, right - left + 1)
    return longest


if __name__ == "__main__":
    print("reverse_string_in_place:", reverse_string_in_place(list("hello")))

    print("is_palindrome('A man, a plan, a canal: Panama'):",
          is_palindrome("A man, a plan, a canal: Panama"))
    print("is_palindrome('hello'):", is_palindrome("hello"))

    print("find_duplicates([1, 2, 3, 2, 4, 1]):", find_duplicates([1, 2, 3, 2, 4, 1]))

    print("two_sum([2, 7, 11, 15], target=9):", two_sum([2, 7, 11, 15], 9))

    print("max_subarray_sum([-2,1,-3,4,-1,2,1,-5,4]):",
          max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]))

    print("max_sum_subarray_of_size_k([2,1,5,1,3,2], k=3):",
          max_sum_subarray_of_size_k([2, 1, 5, 1, 3, 2], 3))

    print("longest_substring_without_repeats('abcabcbb'):",
          longest_substring_without_repeats("abcabcbb"))
