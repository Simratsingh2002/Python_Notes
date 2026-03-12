filename=input("Write your file name")
lines=""
print("write ur content and write exit to exit")
while True:
    line=input()
    if line=="exit":
        break
    else:
        lines=lines+line

#now open the file
file=open(filename,"w")     #now file variable denoted and mod is "w"
#now write
file.write(lines)
#close the file now
file.close()

print("ur task is complete")