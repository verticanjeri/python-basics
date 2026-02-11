with open("chrome.txt",'w') as x:
    x.write("hello python")
#write
with open("chrome.txt",'a') as x:
    x.write("this is some text")
#read
with open("chrome.txt",'r') as file:
    content=file.read()
    print(content)