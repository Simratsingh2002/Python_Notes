def insert_sort(x):
    for i in range(1,len(x)):
        currentvalue=x[i]
        j=i-1
        while j>=0 and x[j]>currentvalue:
            x[j+1]=x[j]
            j=j-1
        x[j+1]=currentvalue
    return x
my_list = [2, 5, 9, 1, 7]
print(insert_sort(my_list))
