from gettext import find

from samba.emulate.traffic import user_name

text="hello, good afternoon"
my_course="python"
#string methods upper(),lower(),replace()
#upper()
print(text)
print(text.upper())
#title
print(text.title)
#replace
print(text.replace("afternoon","evening"))
#len()
print(len(text))
print(len(my_course))
#find
print(text,find("0"))

