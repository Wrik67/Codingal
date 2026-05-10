import array as ar
 
ar = ar.array('i', [10, 20, 30, 40, 50])

# Append an element
ar.append(60)
print("Final array:", ar)
# Insert an element at index 2
ar.insert(2, 25)
print("Final array:", ar)
# Remove an element
ar.remove(40)
print("Final array:", ar)
# Pop the last element
last = ar.pop()

print("Final array:", ar)
print("Popped element:", last)