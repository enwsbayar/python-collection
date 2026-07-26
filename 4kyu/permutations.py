# In this kata, your task is to create all permutations of a non-empty input string and remove duplicates, if present.

# Create as many "shufflings" as you can!

# Examples:

# With input 'a':
# Your function should return: ['a']

# With input 'ab':
# Your function should return ['ab', 'ba']

# With input 'abc':
# Your function should return ['abc','acb','bac','bca','cab','cba']

# With input 'aabb':
# Your function should return ['aabb', 'abab', 'abba', 'baab', 'baba', 'bbaa']

def permutations(s):
    if len(s) <= 1:
        return [s]

    result = set()

    for i, ch in enumerate(s):
        rest = s[:i] + s[i+1:]
        for p in permutations(rest):
            result.add(ch + p)

    return list(result)