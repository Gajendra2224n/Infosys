#create a set
companies = {"River", "OOOO", "BMW", "pit", "Mercedies"}
print(type(companies))

#counting number of elements in set
print(len(companies))

#for max value & min value
print(max(companies))
print(min(companies))

#.add to edd element  
print(companies.add("Tesla"))

#to remove element
print(companies.remove("River"))

#difference between delete and discard is that delete will raise an error if the element is not found, while discard will not raise an error
print(companies.discard("OOOO"))

# the pop method remove the last element from the set
print(companies.pop())

#to delete the set
print(companies.clear())

#union of two sets
old_price={10,20,30,40,50}    
new_price={60,70,80,90,100} 
print(old_price.union(new_price))

#intersection
print(old_price.intersection(new_price))