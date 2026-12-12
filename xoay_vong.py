"""Xoay vòng danh sách tài xế ưu tiên tại điểm đón sân bay của GrabCar."""


def rotate_v1(drivers, k):
    """List MỚI sau khi xoay drivers sang trái k bước (k âm: sang phải); không sửa drivers."""
    # Ý tưởng: mô phỏng đúng từng lượt; độ phức tạp O(k*n) trong trường hợp xấu.
    if not drivers:
        return []

    n = len(drivers)
    steps = k % n
    result = list(drivers)
    for _ in range(steps):
        first = result.pop(0)
        result.append(first)
    return result


def rotate_v2(drivers, k):
    """Cùng kết quả với rotate_v1, cài theo giải pháp thứ hai."""
    # Ý tưởng: tính vị trí bắt đầu rồi ghép hai phần; độ phức tạp O(n).
    if not drivers:
        return []

    n = len(drivers)
    steps = k % n
    return drivers[steps:] + drivers[:steps]


def next_round_message(drivers, k):
    """Thông báo lượt ưu tiên sau k lượt, dùng giải pháp đã chọn."""
    if not drivers:
        return "Chưa có tài xế nào trong hàng."

    result = rotate_v2(drivers, k)
    return (
        f"Sau {k} lượt, tài xế ưu tiên: {result[0]}, "
        f"tiếp theo: {', '.join(result[1:3])}"
    )


if __name__ == "__main__":
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    drivers = ["An", "Bình", "Chi", "Dũng", "Em"]
    print(rotate_v2(drivers, 2))
    print(next_round_message(drivers, 2))
    print(next_round_message(drivers, 7))
    print(next_round_message(drivers, -1))
    print(next_round_message([], 3))
    fleet = [f"TX{k}" for k in range(100000)]
    print(next_round_message(fleet, 99999), "| danh sách gốc:", fleet[0])
