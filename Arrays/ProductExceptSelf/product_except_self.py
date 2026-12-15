""" Leetcode 238: Product of Array Except Self
    Solution using brute force approach
    Time Complexity: O(N^2)
    Space Complexity: O(N) for the result array 
"""

def product_except_self_bf(nums):
    n = len(nums)
    
    # Initialize the result array with 1s since we will be multiplying
    result = [1] * n

    for i in range(n):
        for j in range(n):
            # We want to multiply all elements except the one at index i
            if i != j:
                result[i] *= nums[j]

    return result

"""
    solution using prefix and suffix products
    Time Complexity: O(N)
    Space Complexity: O(N) for the prefix and suffix arrays
    
    nums[i - 1], not nums[i]. Why? Because you want the product of everything BEFORE 
    the current index.
"""

def productExceptSelf(nums):
    n = len(nums)
    # Initialize the result array with 1s since we will be multiplying
    # You could also initialize them with 0 because you overwrite every position before using it.
    # e.g. prefix_products = [0] * n
    
    prefix_products = [1] * n   
    suffix_products = [1] * n
    result = [1] * n
    
    # Calculate prefix products
    for i in range(1, n):
        prefix_products[i] = prefix_products[i - 1] * nums[i - 1]

    # Calculate suffix products
    for i in range(n - 2, -1, -1):
        suffix_products[i] = suffix_products[i + 1] * nums[i + 1]

    # Calculate the final result
    for i in range(n):
        result[i] = prefix_products[i] * suffix_products[i]

    return result


"""
    Optimized solution using prefix and suffix products
    Time Complexity: O(N)
    Space Complexity: O(1) for the result array (excluding the output)
"""

def productExceptSelfOptimized(nums):
    n = len(nums)
    result = [1] * n
    
    # Calculate prefix products and store them in the result array
    for i in range(1, n):
        result[i] = result[i - 1] * nums[i - 1]

    # Calculate suffix products on the fly and multiply with the prefix products
    suffix_product = 1
    for i in range(n - 1, -1, -1):
        result[i] *= suffix_product
        suffix_product *= nums[i]

    return result

if __name__ == "__main__":
    nums = [1, 2, 3, 4]
    
    print(product_except_self_bf(nums))