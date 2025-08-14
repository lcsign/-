
def findarea(r):

    pi = 3.142
    return pi * r * r
r = float(input('请输入圆的半径: '))
area = findarea(r)
print('圆的面积为 %.6f' % area)

#####2

def get_radius():
    r = float(input('请输入圆的半径: '))
    return r

def find_area(r):
    pi = 3.142
    return pi * r * r

def main():
    radius = get_radius()
    area = find_area(radius)
    print(f'圆的面积为 {area:.6f}')

main()