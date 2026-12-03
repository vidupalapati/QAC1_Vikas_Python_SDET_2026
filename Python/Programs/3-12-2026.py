# reversing the order of words in a statement
s = "The name is Vikas vidupalapati"
l=s.split(" ")
print(len(l))
new = []
for i in range(len(l)-1,-1,-1):
    print (l[i],end=" ")

