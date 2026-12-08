
# deep copy
import copy
orignal = [[1, 2, 3, 4, 5, 6],[7, 8, 9, 10, 11, 12]]
shallow=copy.deepcopy(orignal)
orignal[1][4]=20

print(orignal)
print(shallow)