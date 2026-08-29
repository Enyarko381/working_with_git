# def greeting():
#     print("Hello World")

# greeting();


# def square(num):
#     double = num * num;
#     return double

# print(square(13))


# def full_name(first,last):
#     join_string = print(first + " " + last);
#     return join_string

# full_name("Emmanuel", "Nyarko")

# def calculate_area(lenght , width = 10):
#     area = lenght * width;
#     print(area)
#     return area;

# calculate_area(5,50)

# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     return factorial (n -1) * n

# print(factorial(5))


# def safe_divide(a,b):
#     if b == 0:
#         return print("Cannot divide by zero")
#     divide_num = a / b;
#     return divide_num


# print(safe_divide(2,0))


# marks = [23,45,56]
# extra_marks = [27,89,0]

# marks.extend(extra_marks)
# print(marks)



# table = []

# for i in range(1,10):
#     table.append( i * 5);

# print(table)


# my_tubles = (1,2,3,4)

# print(my_tubles[2])

# my_sets = {1,2,4,6}
# print(my_sets, my_sets)


# a = {2,4,6,8,10}
# b = {4,8,12,16,20}

# c = a.union(b)
# d = a.intersection(b)

# print(d)

# favorite_fruit = "lue"
# counter = 0
# for character in favorite_fruit:
#   if character == "b":
#     counter = counter + 1
# print(counter)


# def letter_check(word,letter):
#     for char in word:
#         if char == letter:
#             return True;
#     return False
    


# new_word = letter_check("emmanuel", "m")
# print(new_word)


# def username_generator(firstname,lastname):
#     user_name = firstname[:3] + lastname[:4]

#     if len(firstname) < 3 and len(lastname) < 4:
#         user_name = firstname + lastname
#     return user_name


# print(username_generator("Em", "Nya"))
    





# authors = "Audre Lorde,Gabriela Mistral,Jean Toomer,An Qi,Walt Whitman,Shel Silverstein,Carmen Boullosa,Kamala Suraiyya,Langston Hughes,Adrienne Rich,Nikki Giovanni"

# author_names = authors.split(',')



# author_last = []
# for last in author_names:
#     author_last.append(last.split()[1])

# print(author_last)

# name = "Kendra"
# print("my name is",name)


# print("Enter your name:")
# name = input()

# print("hello " + name)

# base = int(input("Please enter the base of the triangle: "))
# height = int(input("Please enter the height of the triangle: "))

# area = 0.5 * base * height
# print("The area of the triangle is ",area)




# a = input("Enter A: ")
# b = input("Enter B: ")

# temp = a
# a = b
# b = temp

# print("Now A is: ",a)
# print("Now B is: ",b)

# import random

# random_number = [random.randint(1,103) for i in range(102)]

# random_list = random.choice(random_number)
# print(random_list)

# import random

# nums = [1, 2, 3, 4, 5]
# sample_nums = random.sample(nums, 1)
# print(sample_nums)



# for i in range(1,10):
#     print(i)

# numbers=[2,4,5,6,8]

# for i in range(3,21,3):
#     print(i)


# total = 2
# for i in range(1,6):
#     total = total + i
# print(total)


# total = []


# for i in range(1,10):
#     total.append( i * 7)

# print(total)


# for number in range(1,11):
#     print("7 x",number,"=",number * 7)

# name = "PYTHON"


# for names in name:
#     print(names)
    


# for i in range(1,20):
#     print("*" * i)


# for i in range(10,0,-1):
#     print(i)

numbers = [12, 5, 30, 188, 9]

large = 0

for number in numbers:
    if number > large:
        large = number

print(large)





