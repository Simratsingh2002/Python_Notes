f=open("xyz.txt","r")     #denoting first variable, "r" mod wont make new file it will give error
text=f.read()              # mod "r" is always default and it means "rt" readtext its default too
print(text)                #rb means read binary
f.close()              #closing the file

f=open("xyz.txt","w")     #write mode , it willl over write the content
f.write("and im 20 years old")
f.close()

f=open("xyz.txt","a")     #it wont overwrite it appends
f.write("I study in UPEI")
f.close()

#another way to this all is
with open("xyz.txt","a") as f:
    f.write("I am from Mohali")


file=open("xyz.txt","r")
result=file.read()     #will print the whole text
result2=file.read(3)    #it will print first three characters in file
result3=file.readline() #it will print line, this is used when we want to work line by line as,
#a line once read wont be read again it will move further
result4=file.readlines()[1]   #it will print 2nd line
result5=file.readlines()    #it will print all lines
file.close()

f=open("xyz.txt","w")
lines=["line1\n","line2\n","line3\n"]
f.writelines(lines)
f.close()
