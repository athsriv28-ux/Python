l = [8, 45, -3, 2, 9, 7, 23, 8]
print("Original list: ", l)

count = 0
for i in l:
    count += i

avg = count / len(l)

print("\nSum: ", count)
print("Average: ", avg)

l.sort()

print("\nSorted list: ", l)

print("\nSmallest element: ", l[0])
print("Largest element: ", l[-1])

