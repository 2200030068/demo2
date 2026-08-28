numbers = [12, 7, 5, 18, 20, 9, 14]
even_check=filter(lambda x:x%2==0,numbers)
print(list(even_check))

marks = [25, 40, 89, 30, 75, 55, 18]
greater=filter(lambda mark:mark>=35,marks)
print(list(greater))

numbers = [-10, 15, -8, 20, 0, 35, -2]
positive_numbers=filter(lambda x:x>0,numbers)
print(list(positive_numbers))

words = ["cat", "elephant", "dog", "computer", "pen", "keyboard"]
length=filter(lambda word:len(word)>5,words)
print(list(length))

numbers = [10, 12, 15, 18, 20, 23, 25, 31]
mutiples=filter(lambda x:x%5==0,numbers)
print(list(mutiples))

