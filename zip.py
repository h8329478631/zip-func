l1 = [1,2,3,4,5,6,6]
l2 = ["a","b","c","d","e","f","g"]

# expect is op = [(1,"a"),(1,"b"),(2,"a"),(2,"a")]

d = list(zip(l1,l2))

print("tuple in the list:- ",d) # [(1, 'a'), (2, 'b'), (3, 'c'), (4, 'd'), (5, 'e'), (6, 'f')]