Python 3.13.2 (tags/v3.13.2:4f8bb39, Feb  4 2025, 15:23:48) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
a=10
b=5
print(a+b)
15
print(a-b)
5
>>> print(a*b)
50
>>> print(a/b)
2.0
>>> print(a%b)
0
>>> print(a==b)
False
>>> print(a!=b)
True
>>> print(a>b)
True
>>> print(a<b)
False
>>> print(a>=b)
True
>>> print(a<=b)
False
>>> a+=5
>>> print(a)
15
>>> a-=2
>>> print(a)
13
>>> a*=2
>>> print(a)
26
>>> a/=2
>>> print(a)
13.0
>>> print((a>b)and(b>0))
True
>>> print((a<b)or(b>0))
True
>>> print(not(a>b))
False
>>> print(a&b)
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    print(a&b)
TypeError: unsupported operand type(s) for &: 'float' and 'int'
