total = 0

n = int(input("Enter number of students: "))

for i in range(1, n + 1):
    rating = int(input(f"Enter rating from student {i} (1-5): "))
    total = total + rating

average = total / n

print("\nAverage Rating:", average)

if average >= 4:
    print("Performance: Excellent")
elif average >= 3:
    print("Performance: Good")
else:
    print("Performance: Needs Improvement")
