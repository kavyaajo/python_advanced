"""Write a generator for paginated DB results"""

def paginate(data,page_size):
    for i in range(0,len(data),page_size):
        yield data[i:i+page_size]
students = [
    "Anu", "Rahul", "Arjun",
    "Meera", "Akhil", "Neha",
    "Arya", "Vishnu", "Asha"
]
page_size=3
for page in paginate(students,page_size):
    print(page)