import math


def solve_quadratic(a, b, c):
    # 第一步：参数校验 a 是否为 0
    if a == 0:
        return "错误：系数a不能为0，该方程不是一元二次方程"

    # 第二步：计算判别式 delta
    delta = b ** 2 - 4 * a * c

    # 第三步：分情况计算根
    if delta > 0:
        # 两个不同实根
        x1 = (-b + math.sqrt(delta)) / (2 * a)
        x2 = (-b - math.sqrt(delta)) / (2 * a)
        return f"两个不相等实数根：x1={x1:.2f}，x2={x2:.2f}"
    elif delta == 0:
        # 一个重根
        x = -b / (2 * a)
        return f"两个相等实数根（重根）：x={x:.2f}"
    else:
        # 虚根：delta<0，取绝对值开根号，虚部用j表示
        real_part = -b / (2 * a)
        imag_part = math.sqrt(-delta) / (2 * a)
        return f"两个共轭虚数根：x1={real_part:.2f}+{imag_part:.2f}j，x2={real_part:.2f}-{imag_part:.2f}j"


# 测试调用（本地运行验证）
if __name__ == "__main__":
    # 自行输入三组数据测试
    print(solve_quadratic(1, -5, 6))
    print(solve_quadratic(1, 2, 1))
    print(solve_quadratic(1, 2, 5))
    print(solve_quadratic(0, 2, 3))