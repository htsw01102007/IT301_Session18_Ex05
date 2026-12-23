"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def _row_key(row):
    """Khóa sắp xếp: giá tăng dần, cùng giá thì mã tăng dần."""
    return (row[2], row[0])


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    norm_code = code.strip().upper()
    if len(norm_code) != 6 or norm_code[:3] != "DMX" or not (norm_code[3:].isascii() and norm_code[3:].isdigit()):
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")

    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên sản phẩm không được để trống")

    price_error = "Giá phải là số nguyên từ 10 đến 100000"
    if isinstance(price_text, bool):
        raise ValueError(price_error)
    try:
        price = int(str(price_text).strip())
    except ValueError:
        raise ValueError(price_error)
    if not (10 <= price <= 100000):
        raise ValueError(price_error)

    for row in products:
        if row[0] == norm_code:
            raise ValueError(f"Mã đã có: {norm_code}")

    products.append([norm_code, clean_name, price])
    return norm_code


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")

    rows = [row[:] for row in products]
    n = len(rows)
    comps = 0

    if algorithm == "selection":
        for i in range(n - 1):
            min_idx = i
            for j in range(i + 1, n):
                comps += 1
                if _row_key(rows[j]) < _row_key(rows[min_idx]):
                    min_idx = j
            rows[i], rows[min_idx] = rows[min_idx], rows[i]
    elif algorithm == "bubble":
        for i in range(n - 1):
            swapped = False
            for j in range(n - 1 - i):
                comps += 1
                if _row_key(rows[j]) > _row_key(rows[j + 1]):
                    rows[j], rows[j + 1] = rows[j + 1], rows[j]
                    swapped = True
            if not swapped:
                break
    else:  # insertion
        for i in range(1, n):
            key_row = rows[i]
            key_val = _row_key(key_row)
            j = i - 1
            while j >= 0:
                comps += 1
                if _row_key(rows[j]) > key_val:
                    rows[j + 1] = rows[j]
                    j -= 1
                else:
                    break
            rows[j + 1] = key_row

    return rows, comps


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    rows = []
    for n in sizes:
        rng = random.Random(5)
        data = [[f"DMX{i:03d}", "SP", rng.randint(10, 100000)] for i in range(n)]
        ms_sel = round(timeit.timeit(lambda: sort_products(data, "selection"), number=1) * 1000, 1)
        ms_bub = round(timeit.timeit(lambda: sort_products(data, "bubble"), number=1) * 1000, 1)
        ms_ins = round(timeit.timeit(lambda: sort_products(data, "insertion"), number=1) * 1000, 1)
        rows.append((n, ms_sel, ms_bub, ms_ins))
    return rows
