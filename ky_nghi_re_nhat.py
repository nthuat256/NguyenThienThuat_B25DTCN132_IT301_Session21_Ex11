"""Tìm kỳ nghỉ k đêm liên tiếp rẻ nhất trong bảng giá từng đêm trên iVIVU: cửa sổ trượt kích thước cố định."""


def window_totals(nightly, k):
    """Tổng giá của mọi kỳ nghỉ k đêm liên tiếp; k > số đêm trả []; k <= 0 báo ValueError("số đêm phải lớn hơn 0")."""
    if k <= 0:
        raise ValueError("số đêm phải lớn hơn 0")
    if k > len(nightly):
        return []

    total = sum(nightly[:k])
    totals = [total]

    for i in range(k, len(nightly)):
        # Trừ đêm rời cửa sổ, cộng đêm mới vào cửa sổ.
        total += nightly[i] - nightly[i - k]
        totals.append(total)

    return totals


def cheapest_stay(nightly, k):
    """Trả (ngày nhận phòng, tổng giá) rẻ nhất; bằng giá thì lấy ngày sớm nhất."""
    totals = window_totals(nightly, k)
    if not totals:
        return None

    best_day = 0
    best_total = totals[0]
    for day in range(1, len(totals)):
        # Chỉ thay ngày tốt nhất khi rẻ hơn, không thay khi giá bằng nhau.
        if totals[day] < best_total:
            best_day = day
            best_total = totals[day]
    return best_day, best_total


def stays_within(nightly, k, budget):
    """Các ngày nhận phòng tăng dần có tổng giá không vượt ngân sách."""
    days = []
    for day, total in enumerate(window_totals(nightly, k)):
        if total <= budget:
            days.append(day)
    return days


def stay_report(nightly, k, budget):
    """Hai dòng báo cáo, hoặc một dòng khi bảng giá không đủ đêm."""
    if k <= 0:
        raise ValueError("số đêm phải lớn hơn 0")
    if k > len(nightly):
        return [f"{k} đêm: bảng giá chỉ có {len(nightly)} đêm"]

    best_day, best_total = cheapest_stay(nightly, k)
    days = stays_within(nightly, k, budget)
    names = ", ".join(str(day) for day in days) if days else "không có ngày nào"
    return [
        f"{k} đêm rẻ nhất: nhận ngày {best_day}, tổng {best_total}",
        f"Vừa ngân sách {budget}: nhận ngày {names}",
    ]


if __name__ == "__main__":
    nightly = [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]
    for k, budget in [(3, 2500), (3, 2000), (14, 14000), (15, 9999)]:
        for line in stay_report(nightly, k, budget):
            print(line)
    try:
        stay_report(nightly, 0, 1000)
    except ValueError as error:
        print("Lỗi:", error)
