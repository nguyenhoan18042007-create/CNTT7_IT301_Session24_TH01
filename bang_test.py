"""Bảng test cho hàm tính điểm thưởng của Co.opmart: chạy từng dòng (số tiền, điểm mong đợi) với một bản cài đặt và báo dòng sai."""


def make_cases():
    """Có sẵn. Bảng test ban đầu: list (số tiền hóa đơn, điểm mong đợi)."""
    return [(0, 0), (9999, 0), (10000, 1), (250000, 25), (499999, 49)]


def money(value):
    """Có sẵn. 500000 -> "500.000đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def points_v1(amount):
    """Có sẵn. Bản đang chạy (đúng): mỗi 10.000đ được 1 điểm; hóa đơn từ 500.000đ được nhân đôi."""
    points = amount // 10000
    if amount >= 500000:
        points *= 2
    return points


def points_v2(amount):
    """Có sẵn. Bản mới do nhóm khác viết lại, đang chờ kiểm thử."""
    if amount <= 0:
        raise ValueError("Số tiền phải lớn hơn 0")
    points = amount // 10000
    if amount > 500000:
        points *= 2
    return points


def parse_case(text):
    """text dạng "500000 100" (số tiền, điểm mong đợi; số tiền được viết dấu chấm): trả (số tiền, điểm). Số tiền từ 0 đến 100000000, điểm từ 0 đến 20000."""
    fields = text.split()
    if len(fields) != 2:
        raise ValueError("Dòng test gồm số tiền và điểm mong đợi")
    raw, score = fields
    # Chỉ nhận dấu chấm giữa các nhóm hàng nghìn.
    groups = raw.split(".")
    valid = len(groups) == 1 or (1 <= len(groups[0]) <= 3 and all(len(g) == 3 for g in groups[1:]))
    amount = "".join(groups)
    if not valid or not amount.isdecimal() or int(amount) > 100000000:
        raise ValueError("Số tiền phải là số nguyên từ 0 đến 100000000")
    if not score.isdecimal() or int(score) > 20000:
        raise ValueError("Điểm mong đợi phải là số nguyên từ 0 đến 20000")
    return int(amount), int(score)


def add_case(cases, amounts, text):
    """Thêm một dòng test vào cuối cases; amounts là tập số tiền đang có trong bảng (cập nhật luôn). Trả dòng đã thêm."""
    case = parse_case(text)
    amount = case[0]
    if amount in amounts:
        raise ValueError(f"Số tiền đã có trong bảng: {money(amount)}")
    cases.append(case)
    amounts.add(amount)
    return case


def run_table(func, cases):
    """Chạy func với từng dòng test: trả list (số tiền, mong đợi, thực tế, đạt hay không) theo thứ tự bảng. func báo lỗi thì thực tế là chuỗi "lỗi <tên lỗi>" và dòng đó không đạt; các dòng sau vẫn chạy."""
    results = []
    for amount, expected in cases:
        # Lỗi ở một hóa đơn không làm mất kết quả của các dòng sau.
        try:
            actual = func(amount)
        except Exception as exc:
            actual = f"lỗi {type(exc).__name__}"
            ok = False
        else:
            ok = actual == expected
        results.append((amount, expected, actual, ok))
    return results


def summary(results):
    """Trả (số dòng đạt, tổng số dòng, số tiền của dòng sai đầu tiên hoặc None)."""
    passed = 0
    first = None
    for amount, _, _, ok in results:
        if ok:
            passed += 1
        elif first is None:
            first = amount
    return passed, len(results), first
