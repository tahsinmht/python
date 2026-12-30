print("Hello, Python!")

x = 10
y = 20

sum = x + y
sub = x - y
mul = x * y
div = x / y

print(sum)
print(sub)
print(mul)
print(div)

# সিঙ্গেল লাইন কমেন্ট (যোগের কাজ)
x = 10
y = 20

"""


এটি একটি মাল্টিলাইন কমেন্ট।
এখানে যোগ, বিয়োগ, গুণ ও ভাগফল প্রিন্ট করা হচ্ছে।
"""
sum = x + y
print(sum)

# ডেসক্রিপটিভ ও লোয়ার কেস ভেরিয়েবল
total_cost = 100
print(total_cost)

# কেস সেনসিটিভিটি উদাহরণ [00:57:41]
A = 100
a = 10
print(A)  # 100
print(a)  # 10

# Integer (পূর্ণ সংখ্যা)
age = 34
print(age)

# Float (ভগ্নাংশ সংখ্যা) [01:05:04]
marks = 85.5
print(marks)

# Complex Number (জটিল সংখ্যা) [01:06:43]
z = 10 + 20j
print(z)

# String [01:07:54]
name = "Md. Rabbil Hasan"
print(name)

# List (ডুপ্লিকেট ও মিক্সড ডাটা এলাউ করে, ইনডেক্সিং থাকে) [01:09:43]
city = ["Dhaka", "Rangpur", "Khulna"]
mixed_list = [200, 3.14, "Dhaka"]
letter = ["A", "B", "C", "D", "E", "F"]
print(letter[4])  # E

# Tuple (ইমিউটেবল সিকুয়েন্স) [01:17:01]
letters = ("A", "B", "C", "D")
letters_2 = ("A", 10, 3.14)
print(letters[1])  # B

# Range [01:21:41]
numbers = range(1, 10)
print(*numbers)

numbers_2 = range(0, 16, 2)  # ২ করে বাড়বে
print(*numbers_2)

numbers_3 = range(5)  # বাই ডিফল্ট ০ থেকে শুরু হবে
print(*numbers_3)

# Boolean
is_bangladeshi = True
print(is_bangladeshi)

# None Type [01:27:23]
taka = None
print(taka)

# Dictionary (Mapping Type / Key-Value Pair) [01:28:39]
person = {
    "first_name": "Rabbil",
    "last_name": "Hasan",
    "age": 34,
    "is_bangladeshi": True
}
print(person)
print(person["first_name"])

# Set (ডুপ্লিকেট এলাউ করে না, আনঅর্ডার্ড) [01:32:50]
unique_numbers = {1, 2, 3, 4, 5, 5}
print(unique_numbers)

# Frozenset (ইমিউটেবল সেট) [01:35:18]
unique_numbers_2 = frozenset([1, 2, 3, 4, 4, 3, 2, 1])
print(unique_numbers_2)