import cmath
import math


def get_float_input(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("请输入有效的浮点数:")
def solve_quadratic(a,b,c):
    discriminant = b**2 - 4*a*c
    root1=(-b+math.sqrt(discriminant))/(2*a)
    root2=(-b-math.sqrt(discriminant))/(2*a)
    return root1,root2
def main():
    print("求解二元一次方程ax^2+bx+c")
    a = get_float_input("请输入二次项系数:")
    while a == 0:
        print("a不能wei0")
        a = get_float_input("重新输入a")
    b = get_float_input("请输入b")
    c = get_float_input("请输入c")
    root1,root2 = solve_quadratic(a,b,c)
    print(f"方程的解为:{root1}和:{root2}")
    if __name__ == '__main__':

        main()
