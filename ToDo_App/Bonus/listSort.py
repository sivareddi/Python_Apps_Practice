waiting_list = ["Sen", "Ben", "John"]

waiting_list.sort(reverse=True) #descending sort. For Ascending, reverse=False or nothing.
print(waiting_list)
for index, item in enumerate(waiting_list):
    print(f"{index + 1}.{item.capitalize()}" )

str1 = "Hello & World & for Python"
print(str1.split('&'))

