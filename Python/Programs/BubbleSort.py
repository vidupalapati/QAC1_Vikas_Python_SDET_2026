#With Function

# def bubble_sort(arr):
#     for i in range(len(arr)):
#         for j in range(len(arr)-1):
#             if arr[j] > arr[j+1]:
#                 arr[j], arr[j+1] = arr[j+1], arr[j]
#     return arr
#
# print(bubble_sort([5,4,3,2,1]))

#Without function
arr1=[64,35,21,78,54,90,11,9]

for i in range(len(arr1)):
    for j in range(0,len(arr1)-i-1):
        if arr1[j]>arr1[j+1]:
            temp=arr1[j]
            arr1[j]=arr1[j+1]
            arr1[j+1]=temp
print(arr1)


