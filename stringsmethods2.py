Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #join()
>>> a="python","java","c"
>>> "".join(a)
'pythonjavac'
>>> " ".join(a)
'python java c'
>>> #formatting
>>> a=10
>>> b=20
>>> print(a+b)
30
>>> print("The sum is ",a+b)
The sum is  30
>>> a="vij"
>>> print("the city is",a)
the city is vij
>>> b="python"
>>> print("The course is",b)
The course is python
>>> #concatenation
>>> a="python"
>>> b="course'
SyntaxError: unterminated string literal (detected at line 1)
>>> b="course"
>>> print(a+b)
pythoncourse
>>> print(a+" "+b)
python course
>>> fname="G"
>>> lname="chandra"
>>> print(fname+lname)
Gchandra
>>> print(fname+" "+lname)
G chandra
>>> print(fname.title()+" "+lname.title())
G Chandra
>>> print((fname+" "+lname).title())
G Chandra
>>> #format method
>>> a="motu"
>>> b="patlu"
>>> print("hello {}{}".format(a,b))
hello motupatlu
>>> print("hello {} {}".format(a,b))
hello motu patlu
print("hello {} hello {}".format(a,b))
hello motu hello patlu
#fstring
a="micky"
b="mouse"
print(f"hello {a}{b}")
hello mickymouse
print(f"hello {a} {b}")
hello micky mouse
print(f"hello {a} hello {b}")
hello micky hello mouse
#indexing
#positive indexing
a="iam in class"
a[8]+a[9]+a[10]+a[11]+a[12]
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    a[8]+a[9]+a[10]+a[11]+a[12]
IndexError: string index out of range
a="i am in class"
a[8]+a[9]+a[10]+a[11]+a[12]
'class'
a[5]+a[6]
'in'
a[1]+a[4]+a[7]
'   '
a[1]
' '
a="vijayawada is a royal city"
a[16]+a[17]+a[18]+a[19]+a[20]
'royal'
a[22]+a[23]+a[24]+a[25]
'city'
a[11]+a[12]
'is'
b="vizag is a city of density"
b[11]+b[12]+b[13]+b[14]
'city'
b[19]+b[20]+b[21]+b[22]+b[23]+b[24]+b[25]
'density'
b[0]+b[1]+b[2]+b[3]+b[4]
'vizag'
#negative indexing
a="I am in python class"
a[-12]+a[-11]+a[-10]+a[-9]+a[-8]+a[-7]
'python'
a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'class'
a[-18]+a[-17]
'am'
b="simple is better than complex"
b[-7]+b[-6]+b[-5]+b[-4]+b[-3]+b[-2]+b[-1]
'complex'
b[-19]+b[-18]+b[-17]+b[-16]+b[-15]+b[-14]
'better'
b[-29]+b[-28]+b[-27]+b[-26]+b[-25]+b[-24]
'simple'
#slicing
#positive slicing
a="work until you succeed"
a[5:11]
'until '
a[5:10]
'until'
a[:4}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
a[:4]
'work'
a[11:14]
'you'
[15:]
SyntaxError: invalid syntax
a[15:]
'succeed'
b="codegnan it solutions"
a[9:12]
'l y'
b[9:12]
'it '
b[9:11]
'it'
b[4:8]
'gnan'
b[12:20]
'solution'
#negative indexing
a="i am learning python"
a[-15:-10]
'learn'
a[-6:]
'python'
b="i love python"
b[-11:-7]
'love'
b[-6:]
'python'
