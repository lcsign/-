a=float(input('请输入一个边长:'))
b=float(input('请输入三家乡第二个边长:'))
c=float(input('请输入三角形第三个边长:'))
s= (a+b+c)/2
area = (s*(s-a)*(s-b)*(s-c)) ** 0.5
print('三角形的面积为 %0.2f' %area)