class StarPrinter:
    def __init__(self):
        pass

    def right_triangle(self, n):
        lines = []
        for i in range(1, n + 1): # 1, 2, ..., n
            lines.append("*" * i)
        return "\n".join(lines)

    def inverted_triangle(self, n):
        lines = []
        for i in range(n, 0, -1): # n, n-1, ..., 1
            lines.append("*" * i)
        return "\n".join(lines)

    def equilateral_triangle(self, n):
        lines = []
        for i in range(n): # 0, 1, ..., n-1
            spaces = " " * (n - 1 - i) # n-1, n-2, ..., 0
            stars = "*" * (2 * i + 1) # 1, 3, 5, ..., 2*n-1
            lines.append(spaces + stars)
        return "\n".join(lines)

    def diamond(self, n):
        lines = []
        for i in range(n): # 0, 1, ..., n-1
            spaces = " " * (n - 1 - i) # n-1, n-2, ..., 0
            stars = "*" * (2 * i + 1) # 1, 3, 5, ..., 2*n-1
            lines.append(spaces + stars)
        for i in range(n - 2, -1, -1): # n-2, n-3, ..., 0
            spaces = " " * (n - 1 - i) # n-1, n-2, ..., 0
            stars = "*" * (2 * i + 1) # 1, 3, 5, ..., 2*n-1
            lines.append(spaces + stars)
        return "\n".join(lines)
