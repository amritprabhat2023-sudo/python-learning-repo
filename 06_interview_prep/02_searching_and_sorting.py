"""
Searching & Sorting: implementing the classics by hand, then using
Python's built-ins the right way.

Interviewers care less about you memorizing sort implementations and more
about you knowing their time/space complexity and when to just call
sorted()/list.sort() with a `key=` function instead of reinventing one.
"""


def linear_search(nums, target):
    """O(n) time, O(1) space. Only choice when the data isn't sorted."""
    for index, value in enumerate(nums):
        if value == target:
            return index
    return -1


def binary_search(nums, target):
    """Requires a SORTED list. O(log n) time, O(1) space.
    Halve the search space every iteration by comparing against the middle.
    """
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def binary_search_recursive(nums, target, low=0, high=None):
    """Same algorithm as above, recursive form — useful to show you can
    reason about both iterative and recursive versions.
    """
    if high is None:
        high = len(nums) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if nums[mid] == target:
        return mid
    elif nums[mid] < target:
        return binary_search_recursive(nums, target, mid + 1, high)
    else:
        return binary_search_recursive(nums, target, low, mid - 1)


def bubble_sort(nums):
    """O(n^2) time, O(1) space. Repeatedly swap adjacent out-of-order pairs.
    Rarely used in practice but a common warm-up question.
    """
    nums = nums.copy()
    n = len(nums)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if nums[j] > nums[j + 1]:
                nums[j], nums[j + 1] = nums[j + 1], nums[j]
                swapped = True
        if not swapped:
            break  # already sorted, no need to keep looping
    return nums


def selection_sort(nums):
    """O(n^2) time, O(1) space. Repeatedly select the minimum of the
    remaining unsorted part and swap it into place.
    """
    nums = nums.copy()
    n = len(nums)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if nums[j] < nums[min_index]:
                min_index = j
        nums[i], nums[min_index] = nums[min_index], nums[i]
    return nums


def insertion_sort(nums):
    """O(n^2) worst case, but O(n) if the input is nearly sorted.
    Builds the sorted portion one element at a time, like sorting playing
    cards in your hand.
    """
    nums = nums.copy()
    for i in range(1, len(nums)):
        key = nums[i]
        j = i - 1
        while j >= 0 and nums[j] > key:
            nums[j + 1] = nums[j]
            j -= 1
        nums[j + 1] = key
    return nums


def merge_sort(nums):
    """O(n log n) time, O(n) space. Divide-and-conquer: split in half,
    sort each half, merge the two sorted halves.
    """
    if len(nums) <= 1:
        return nums
    mid = len(nums) // 2
    left = merge_sort(nums[:mid])
    right = merge_sort(nums[mid:])
    return _merge(left, right)


def _merge(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def builtin_sort_examples():
    """Python's Timsort (used by sorted()/list.sort()) is O(n log n) and
    highly optimized in C. Always prefer it over a hand-rolled sort in
    real code; only implement sorts yourself to demonstrate understanding.
    """
    words = ["banana", "kiwi", "apple", "fig"]

    by_length = sorted(words, key=len)

    people = [{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}]
    by_age = sorted(people, key=lambda person: person["age"])

    descending = sorted([5, 2, 9, 1], reverse=True)

    return by_length, by_age, descending


if __name__ == "__main__":
    data = [5, 2, 9, 1, 5, 6]

    print("linear_search(data, 9):", linear_search(data, 9))

    sorted_data = sorted(data)
    print("sorted_data:", sorted_data)
    print("binary_search(sorted_data, 6):", binary_search(sorted_data, 6))
    print("binary_search_recursive(sorted_data, 1):",
          binary_search_recursive(sorted_data, 1))

    print("bubble_sort(data):", bubble_sort(data))
    print("selection_sort(data):", selection_sort(data))
    print("insertion_sort(data):", insertion_sort(data))
    print("merge_sort(data):", merge_sort(data))

    by_length, by_age, descending = builtin_sort_examples()
    print("sorted by word length:", by_length)
    print("people sorted by age:", by_age)
    print("descending sort:", descending)
