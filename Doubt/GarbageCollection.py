import sys
# How Garbage Collection Works in Python

x = "string"

print("String:", sys.getrefcount(x))
print("String is immortal:", sys._is_immortal(x),"\n")

y = 10
print("Integer:", sys.getrefcount(y))
print("Integer is immortal:", sys._is_immortal(y),"\n")


b = True
print("Boolean:", sys.getrefcount(b))
print("Boolean is immortal:", sys._is_immortal(b),"\n")


z = 10.5
print("Float:", sys.getrefcount(z))
print("Float is immortal:", sys._is_immortal(z),"\n")


l = [10,20,30,40]
print("List:", sys.getrefcount(l))
print("List is immortal:", sys._is_immortal(l),"\n")

t = (10,20,30,40)
print("Tuple:", sys.getrefcount(t))
print("Tuple is immortal:", sys._is_immortal(t),"\n")

s = {10,20,30,40}
print("Set:", sys.getrefcount(s))
print("Set is immortal:", sys._is_immortal(s),"\n")

frozen_s = frozenset([10,20,30,40])
print("Frozen Set:", sys.getrefcount(frozen_s))
print("Frozen Set is immortal:", sys._is_immortal(frozen_s),"\n")