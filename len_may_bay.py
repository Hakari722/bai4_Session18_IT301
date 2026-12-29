"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    clean = text.strip().upper()
    if len(clean) >= 2 and clean[:-1].isdigit() and clean[-1] in "ABCDEF":
        row = int(clean[:-1])
        if 1 <= row <= 40:
            return (row, clean[-1])
    raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    clean = name.strip().lower()
    for index, group_name in enumerate(GROUPS):
        if group_name.lower() == clean:
            return index
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    ticket_code = ticket.strip().upper()
    if not (len(ticket_code) == 6 and ticket_code.startswith("VJ") and ticket_code[2:].isdigit()):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    if any(p[0].upper() == ticket_code for p in passengers):
        raise ValueError(f"Hành khách đã check-in: {ticket_code}")

    rank = group_rank(group)
    row, letter = parse_seat(seat)
    canonical_seat = f"{row}{letter}"
    if any(p[2].upper() == canonical_seat for p in passengers):
        raise ValueError(f"Ghế {canonical_seat} đã có người")

    passengers.append([ticket_code, GROUPS[rank], canonical_seat])
    return ticket_code


def _boarding_key(passenger):
    """Khóa xếp thứ tự lên máy bay: (hạng nhóm tăng, -hàng ghế giảm, chữ ghế tăng)."""
    rank = group_rank(passenger[1])
    row, letter = parse_seat(passenger[2])
    return (rank, -row, letter)


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    rows = [p[:] for p in passengers]
    for i in range(1, len(rows)):
        current = rows[i]
        current_key = _boarding_key(current)
        j = i - 1
        while j >= 0 and _boarding_key(rows[j]) > current_key:
            rows[j + 1] = rows[j]
            j -= 1
        rows[j + 1] = current
    return rows


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    total = len(passengers)
    clean_k = k_text.strip()
    if not clean_k.isdigit() or not 1 <= int(clean_k) <= total:
        raise ValueError(f"Số khách phải từ 1 đến {total}")
    k = int(clean_k)
    ordered = boarding_order(passengers)
    selected_tickets = [p[0] for p in ordered[:k]]
    selected_set = set(selected_tickets)
    passengers[:] = [p for p in passengers if p[0] not in selected_set]
    return selected_tickets
