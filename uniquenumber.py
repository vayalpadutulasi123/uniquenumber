def find_unique(arr):
    d={}
    for i in range(len(arr)):
        if arr[i] in d:
            d[arr[i]]+=1
        else: 
            d[arr[i]]=1
    print(d)
    for key,value in d.items():
        if value==1:
            return key
arr=[1,2,3,4,5,6,1,23,3,4,5]
print(find_unique(arr))
       

    