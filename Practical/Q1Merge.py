def merge_sort(arr):
    if len(arr)<=1:
        return arr

    mid =len(arr)//2
    left_half=merge_sort(arr[mid:])
    right_half=merge_sort(arr[:mid])
    return merge(left_half,right_half) 

def merge(left,right):
    i=0
    j=0
    result=[]

    while i < len(left) and j<len(right):
        if left[i]<=right[j]:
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

nums = list(map(int,input("Enter elements: ").split()))

print("Sorted array:",merge_sort(nums))

# nums =[28, 17, 44, 5, 10, 81, 11]
# print(merge_sort(nums))        


        