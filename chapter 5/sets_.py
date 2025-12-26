s=() #this is an empty set 
#s={} not this 
s={1,5,6,7,8,9,5,5,5,2}

print(s)
s.add(4)
print(s)
s.remove(6)
print (s)

s1={12,6,8,9,5,4}
s2={12,65,3,2,1,13}

print(s1.union(s2))
print(s1.intersection(s2))

print({9,8}.issubset(s1))
print({6,8}.issuperset(s1))