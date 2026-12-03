# Name: Abhishek Kumar
# Roll No.: 250000101005
# Course: B.Tech CSE, 2nd Year, Section A
# University: Veer Madho Singh Bhandari Uttarakhand Technical University, Dehradun

marks = []
for i in range(5):
    mark = float(input("Enter marks: "))
    marks.append(mark)
total = sum(marks)
average = total / 5
print("Total =", total)
print("Average =", average)
