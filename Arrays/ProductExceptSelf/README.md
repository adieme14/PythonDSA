# Prefix and Suffix Technique
Useful for array problems involving products, sums, counts, and ranges.

- Product of array except self
- Maximum or minimum prefix/suffix questions
- Subarray sums or products
- Trapping rain water
- Candy distribution
- Range-related calculations

## Understand the basic idea

The prefix and suffix technique builds a result using information from both sides of an array.

- **Prefix:** Information collected from the beginning of an array up to the current position.
- **Suffix:** Information collected from the end of an array back toward the current position.
- The answer for an element is usually found by combining its prefix and suffix values


## Why it matters

Instead of recalculating the same work for every element, you reuse previous calculations.

- Naive complexity: often `O(n²)`
- Prefix/suffix approach: usually `O(n)` time and `O(1)` extra space, excluding the result array

# Recognize when to use prefix and suffix

Question wording	                        Possible technique
Product of everything except self	        Prefix + suffix
Sum of everything to the left	            Prefix
Sum of everything to the right	            Suffix
Range sum queries	                        Prefix sums
Running total	                            Prefix
Subarray sum	                            Prefix sums + hashmap
Maximum product except current	            Prefix + suffix variations


## Practice checklist

1. Decide what value should accumulate in the prefix pass.
2. Decide whether the answer needs the value before or including the current element.
3. Store prefixes in the result array when possible.
4. Perform a suffix pass and combine suffix information with prefixes.
5. Verify edge cases: empty arrays, one element, duplicates, and zeros.

# Formula

prefix[i] = prefix[i - 1] + nums[i]

# Prefix sum example:

nums = [2, 3, 4, 5, 6]

prefix = [0] * len(nums)
prefix[0] = nums[0]

for i in range(1, len(nums)):
    prefix[i] = prefix[i - 1] + nums[i]

print(prefix)    # output: [2, 5, 9, 14, 20]

## Let's break it down:
- prefix[i]: Where we store the current prefix sum.
- prefix[i - 1]: The previous prefix sum.
- nums[i]: The current number.

prefix[2] = prefix[1] + nums[2]
prefix[2] = 5 + 4
prefix[2] = 9