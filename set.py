Python 3.7.6 (tags/v3.7.6:43364a7ae0, Dec 19 2019, 00:42:30) [MSC v.1916 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> #sets{}
>>> a={2,6.7,"python",7+9j,True,False}
>>> print(a)
{False, True, 2, (7+9j), 6.7, 'python'}
>>> type(a)
<class 'set'>
>>> #add()
>>> a={2,3,4,5,6}
>>> a.add(10)
>>> a
{2, 3, 4, 5, 6, 10}
>>> a={1,2,3,4,5,6}
>>> b={4,5,6}
>>> b.issubset(a)
True
>>> a.issubset(b)
False
>>> a={6,7,8,9,10,11,12}
>>> b={9,10,11,12}
>>> a.issuperset(b)
True
>>> b.issuperset(a)
False
>>> 
>>> #union()
>>> a={1,2,3,4,5,6,7}
>>> b={5,6,7,8,9,10,11}
>>> a.union(b)
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11}
>>> #intersection
>>> a={4,5,6,7,8,9}
>>> b={6,7,8,9,10}
>>> a.intersection(b)
{8, 9, 6, 7}
>>> #update()
>>> a={3,4,5,6,7,8}
>>> b={5,6,7,8,9,10}
>>> a.update(b)
>>> a
{3, 4, 5, 6, 7, 8, 9, 10}
>>> b
{5, 6, 7, 8, 9, 10}
>>> b.update(a)
>>> \
  b
{3, 4, 5, 6, 7, 8, 9, 10}
>>> a={3,4,5,6,7,8,9}
>>> b={6,7,8,9,10,11}
>>> a.difference(b)
{3, 4, 5}
>>> b.difference(a)
{10, 11}
>>> a={2,3,4,5,6,7}
>>> b
{6, 7, 8, 9, 10, 11}
>>> a={2,3,4,5,6,7}
>>> b={1,5,6,7,8,9,10}
>>> a.symmetric_difference(b)
{1, 2, 3, 4, 8, 9, 10}
>>> a={10,11,12,13,14,15}
>>> b={13,14,15,16,17,18}
>>> a.intersection_update(b)
>>> a
{13, 14, 15}
>>> a
{13, 14, 15}
>>> b.intersection_update(a)
>>> b
{13, 14, 15}
>>> b
{13, 14, 15}
>>> a={4,5,6,7,8,9,10}
>>> b={7,8,9,10,11,12}
>>> a.difference_update(b)
>>> a
{4, 5, 6}
>>> b.difference_update(a)
>>> b
{7, 8, 9, 10, 11, 12}
>>> a={3,4,5,6,7,8}
>>> b={1,2,3,4,5,6}
>>> a.symmetric_difference_update(b)
>>> a
{1, 2, 7, 8}
>>> a
{1, 2, 7, 8}
>>> b.symmetric_difference_update(a)
>>> b
{3, 4, 5, 6, 7, 8}
>>> b
{3, 4, 5, 6, 7, 8}
>>> a={3,4,5,6,7,8,9,10}
>>> b={9,10,11,12,13,14}
>>> a.copy()
{3, 4, 5, 6, 7, 8, 9, 10}
>>> a
{3, 4, 5, 6, 7, 8, 9, 10}
>>> a.clear()
>>> a
set()
>>> b=set()
>>> b.add(20)
>>> b
{20}
>>> a={10,20,30,40,50}
>>> a.pop()
40
>>> a.remove(30)
>>> a
{10, 50, 20}
>>> a={100,200,300,400}
>>> b={300,400,500,600}
>>> a.discard(100)
>>> a
{200, 400, 300}
>>> a={1,2,3,4,5}
>>> b={6,7,8,9,10}
>>> a.isdisjoint(b)
True
>>> a={4,5,6,7}
>>> b={1,2,3,5}
>>> a.isdisjoint(b)
False
>>> len(a)
4
>>> 