# # # # def bubble_sort(arr):
# # # #     n=len(arr)
# # # #     for i in range(n):
# # # #         for j in range(0,n-i-1):
# # # #             if arr[j]>arr[j+1]:
# # # #                 arr[j],arr[j+1]=arr[j+1],arr[j]
# # # #     return arr

# # # # arr = list(map(int,input("enter ele: ").split()))
# # # # print(bubble_sort(arr))                

# # # def binary_search(arr,key):
# # #     low=0
# # #     high=len(arr)

# # #     while low<=high:
# # #         mid=(low+high)//2
# # #         if arr[mid]==key:
# # #             return mid
# # #         elif arr[mid]<key:
# # #             low=mid+1

# # #         else:
# # #             high=mid-1

# # #     return -1

# # # arr = list(map(int,input("enter ele: ").split()))
# # # key=int(input("choose ele: "))
# # # result=binary_search(arr,key)
# # # if result !=-1:
# # #     print("found at",result)
# # # else:
# # #     print("not found")                

# # def linear_search(arr,key):
# #     for i in range(len(arr)):
# #         if arr[i]==key:
# #             return i

# #     return arr

# # arr = list(map(int,input("enter ele: ").split()))
# # key=int(input("choose ele: "))
# # result=linear_search(arr,key)
# # if result !=-1:
# #     print("found at",result)
# # else:
# #     print("not found") 
    

# def merge_sort(arr):
#     if len(arr)<=1:
#         return arr

#     mid = len(arr)//2
#     left_half=merge_sort(arr[:mid])
#     right_half=merge_sort(arr[mid:])

#     return merge(left_half,right_half)

# def merge(left,right):
#     i=0
#     j=0
#     result=[]

#     while i<len(left) and j<len(right):
#         if left[i]<right[j]:
#             result.append(left[i])
#             i+=1
#         else:
#             result.append(right[j])   
#             j+=1

#     while i<len(left):
#         result.append(left[i])
#         i+=1

#     while j<len(right):
#         result.append(right[j])
#         j+=1

#     return result

# arr = list(map(int,input("enter ele: ").split()))
# print(merge_sort(arr))                
    
def quick_sort(arr):
    if len(arr)<=1:
        return arr

    pivot=arr[-1]
    left=[]
    right=[]

    for i in arr[:-1]:
        if i<=pivot:
            left.append(i)
        else:
            right.append(i)

    return quick_sort(left)+[pivot]+quick_sort(right)

arr = list(map(int,input("enter ele: ").split()))
print(quick_sort(arr))
# # # def bubble_sort(arr):
# # #     n=len(arr)
# # #     for i in range(n):
# # #         for j in range(0,n-i-1):
# # #             if arr[j]>arr[j+1]:
# # #                 arr[j],arr[j+1]=arr[j+1],arr[j]
# # #     return arr

# # # arr = list(map(int,input("enter ele: ").split()))
# # # print(bubble_sort(arr))                

# # def binary_search(arr,key):
# #     low=0
# #     high=len(arr)

# #     while low<=high:
# #         mid=(low+high)//2
# #         if arr[mid]==key:
# #             return mid
# #         elif arr[mid]<key:
# #             low=mid+1

# #         else:
# #             high=mid-1

# #     return -1

# # arr = list(map(int,input("enter ele: ").split()))
# # key=int(input("choose ele: "))
# # result=binary_search(arr,key)
# # if result !=-1:
# #     print("found at",result)
# # else:
# #     print("not found")                

# def linear_search(arr,key):
#     for i in range(len(arr)):
#         if arr[i]==key:
#             return i

#     return arr

# arr = list(map(int,input("enter ele: ").split()))
# key=int(input("choose ele: "))
# result=linear_search(arr,key)
# if result !=-1:
#     print("found at",result)
# else:
#     print("not found") 
    

# def merge_sort(arr):
#     if len(arr)<=1:
#         return arr

#     mid = len(arr)//2
#     left_half=merge_sort(arr[:mid])
#     right_half=merge_sort(arr[mid:])

#     return merge(left_half,right_half)

# def merge(left,right):
#     i=0
#     j=0
#     result=[]

#     while i<len(left) and j<len(right):
#         if left[i]<right[j]:
#             result.append(left[i])
#             i+=1
#         else:
#             result.append(right[j])   
#             j+=1

#     while i<len(left):
#         result.append(left[i])
#         i+=1

#     while j<len(right):
#         result.append(right[j])
#         j+=1

#     return result

# arr = list(map(int,input("enter ele: ").split()))
# print(quick_sort(arr))                
    
        
