
'''
import numpy as np
numbers = np.array([10,20,30,40,50])
total=np.sum(numbers)
average=np.mean(numbers)
print("Numbers: ",numbers)
print("Total: ",total)
print("Average: ",average)

'''
'''
import numpy as np
temp = np.array([30,32,31,29,35])
max_temp = np.max(temp)
min_temp = np.min(temp)
avg_temp = np.mean(temp)

print("Temperature: ",temp)
print("Max: ",max_temp)
print("Min: ",min_temp)
print("Average: ",avg_temp)
'''

'''
import numpy as np
marks = np.array([45,60,75,80,50])
updated_marks = marks + 5
passed = updated_marks >= 50
print("Original marks: ",marks)
print("Updated Marks: ",updated_marks)
print("Pass Status: ",passed)
'''

import numpy as np
arr=np.array([10,20,30,40,50])

print("Array :",arr)

print("Sum: ",np.sum(arr))

print("Mean: ",np.mean(arr))

print("Maximum: ",np.max(arr))

print("Mininimum: ",np.min(arr))

print("After Multiplication: ",arr * 2)

print("Values greater than 25: ",arr[arr > 25])

