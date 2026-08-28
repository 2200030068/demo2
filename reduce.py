from functools import reduce
numbers = [10, 20, 30, 40, 50]
total=reduce(lambda x,y:x+y,numbers)
print(total)

numbers = [2, 3, 4, 5]
product=reduce(lambda x,y:x*y,numbers)
print(product)

numbers = [45, 12, 98, 67, 21]
largest_number=reduce(lambda x,y:x if x>y else y,numbers)
print(largest_number)

numbers = [34, 8, 76, 12, 4, 91]
smallest_number=reduce(lambda x,y:x if x<y else y,numbers)
print(smallest_number)

words = ["apple", "banana", "kiwi", "watermelon", "grapes"]
longest_words=reduce(lambda x,y:x if len(x)>len(y) else y,words)
print(longest_words)

