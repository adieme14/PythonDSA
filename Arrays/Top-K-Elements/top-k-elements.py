""" Leetcode Problem: 347. Top K Frequent Elements
    
    Solution 1: sorting the frequency dictionary and returning the first k elements
    Time complexity: O(n log n) where n is the number of unique elements in the input list
    Space complexity: O(n) where n is the number of unique elements in the input list   
"""

def top_k_frequent_sort(nums, k):
    # Count the frequency of each element
    freq = {}
    for num in nums:
        freq[num] = freq.get(num, 0) + 1

    # Sort elements by frequency in descending order
    # sorted_items = sorted(freq.items(), key=lambda x: x[1], reverse=True)
    sorted_nums = sorted(freq, key= freq.get, reverse=True)
    # Return the first k elements
    # return [item[0] for item in sorted_items[:k]]
    return sorted_nums[:k]

""" Solution 2: using bucket sort to group elements by frequency
    Time complexity: O(n) where n is the number of elements in the input list
    Space complexity: O(n) where n is the number of elements in the input list
"""

def top_k_frequent_bucket(nums, k):
    # Count the frequency of each element
    freq = {}
    for num in nums:
        freq[num] = freq.get(num, 0) + 1

    # Create a list of empty lists for the buckets
    buckets = [[] for _ in range(len(nums) + 1)]

    # Place each number in the corresponding bucket based on its frequency
    for num, count in freq.items():
        buckets[count].append(num)

    # Gather the top k frequent elements from the buckets
    result = []
    for i in range(len(buckets) - 1, 0, -1):
        for num in buckets[i]:
            result.append(num)
            if len(result) == k:
                return result
            
 
if __name__ == "__main__":
    nums = [1,2,1,2,1,2,3,1,3,2]
    k = 2
    
    print(top_k_frequent_sort(nums, k))