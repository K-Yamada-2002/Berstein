from itertools import product
A='123'
F4=set('1312 2131 1313 3131'.split())
def words(n):return map(''.join,product(A,repeat=n))
def legal(w,B):return not any(b in w for b in B)
