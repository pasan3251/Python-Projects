friends = ["Kevin", "Karen", "Jim", "Oscar", "Toby"]

print(friends)

print(*friends)

print(friends[0])
print(friends[3])
print(friends[-1])
print(friends[-2])

# print(friends[6])   -  indexOutOfBound Error

print(friends[:])
print(friends[:3])
print(friends[2:])
print(friends[1:3])

friends[1] = "Mike"


lucky_numbers = [1, 7, 10, 16, 25]

# extend the friends list by adding lucky_numbers list elements to it
friends.extend(lucky_numbers)
print(friends)      # Output: ['Kevin', 'Mike', 'Jim', 'Oscar', 'Toby', 1, 7, 10, 16, 25]

# -----------------------------------------------------------------------------

friends = ["Kevin", "Karen", "Jim", "Oscar", "Toby"]

# append "Kreed" to the end of friends list
friends.append("Kreed")
print(friends)      # Output: ['Kevin', 'Mike', 'Jim', 'Oscar', 'Toby', 'Kreed']

# insert "Kelly" at index 1
friends.insert(1, "Kelly")
print(friends)      # Output: ['Kevin', 'Kelly', 'Mike', 'Jim', 'Oscar', 'Toby', 'Kreed']

friends.remove("Jim")
print(friends)      # Output: ['Kevin', 'Kelly', 'Mike', 'Oscar', 'Toby', 'Kreed']

friends.pop()       # removes the last element
print(friends)      # Output: ['Kevin', 'Kelly', 'Mike', 'Oscar', 'Toby']

# friends.clear()
# print(friends)      # Output: []

print(friends.index("Oscar"))   # Output: 3

print(friends.count("Kevin"))   # Output: 1


friends.sort()
print(friends)      # Output: ['Kelly', 'Kevin', 'Mike', 'Oscar', 'Toby']

lucky_numbers.reverse()
print(lucky_numbers)  # Output: [25, 16, 10, 7, 1]

friends2 = friends.copy()
print(friends2)      # Output: ['Kelly', 'Kevin', 'Mike', 'Oscar', 'Toby']
