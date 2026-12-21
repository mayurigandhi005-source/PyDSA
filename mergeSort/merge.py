# def merge_sort(arr):
#     if len(arr) <= 1:
#         return arr

#     mid = len(arr) // 2
#     left_half = merge_sort(arr[:mid])
#     right_half = merge_sort(arr[mid:])

#     return merge(left_half, right_half)


# def merge(left, right):
#     i = 0
#     j = 0
#     result = []

#     while i < len(left) and j < len(right):
#         if left[i] <= right[j]:
#             result.append(left[i])
#             i += 1
#         else:
#             result.append(right[j])
#             j += 1

#     while i < len(left):
#         result.append(left[i])
#         i += 1

#     while j < len(right):
#         result.append(right[j])
#         j += 1

#     return result


# # Example usage
# nums = [38, 27, 43, 3, 9, 82, 10]
# print(merge_sort(nums))






def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid =len(arr)//2
    left_half = merge_sort(arr[mid:])
    right_half = merge_sort(arr[:mid])

    return merge(left_half,right_half)

def merge(left,right):
    i=0
    j=0
    result=[]

    while i < len(left) and j<len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1

    while i<len(left):
        result.append(left[i])
        i+=1

    while j<len(right):
        result.append(right[j])
        j+=1

    return result

nums=[10,67,32,56,98,56]
print(merge_sort(nums))        
