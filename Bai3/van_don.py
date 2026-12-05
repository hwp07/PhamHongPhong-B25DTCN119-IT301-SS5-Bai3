"""Nghiệp vụ kiểm tra mã vận đơn tại bưu cục J&T Express.

Mã vận đơn gồm "JT" và 10 chữ số; chữ số cuối là chữ số kiểm tra theo thuật toán Luhn:
đi từ chữ số cuối sang trái, gấp đôi các chữ số ở vị trí thứ 2, 4, 6... (nếu được số lớn hơn 9 thì trừ 9), cộng tất cả;
mã đúng khi tổng chia hết cho 10. Các hàm xử lý chuỗi và list viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_PARCELS = [["JT8402193752", "Nguyễn Hoài An"], ["JT5120064380", "Trần Bảo Ngọc"], ["JT7301182643", "Lê Quốc Huy"]]


def make_parcels():
    """Có sẵn. Trả về bản sao danh sách đơn đã nhận."""
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    """Bỏ mọi dấu cách và dấu gạch ngang, đổi chữ thường thành chữ hoa. Đệ quy, không vòng lặp, không replace()."""
    if not text:
        return ""
    first_char = text[0]
    rest = clean(text[1:])
    if first_char in (" ", "-"):
        return rest
    return first_char.upper() + rest


def luhn_sum(digits, double):
    """Tổng Luhn của chuỗi chữ số, xét từ chữ số cuối; double cho biết chữ số cuối có được gấp đôi không. Đệ quy, không vòng lặp."""
    if not digits:
        return 0
    last_digit = int(digits[-1])
    if double:
        val = last_digit * 2
        if val > 9:
            val -= 9
    else:
        val = last_digit
    return val + luhn_sum(digits[:-1], not double)


def check_digit(body):
    """Chữ số kiểm tra (0-9) cho 9 chữ số đầu body, để mã body + chữ số đó đúng theo Luhn."""
    cleaned_body = clean(body)
    if len(cleaned_body) != 9 or not cleaned_body.isdigit():
        raise ValueError("Cần đúng 9 chữ số")
    total = luhn_sum(cleaned_body, True)
    return (10 - (total % 10)) % 10


def normalize(text):
    """Làm sạch mã; sai dạng báo ValueError("Mã vận đơn phải gồm JT và 10 chữ số"). Trả về mã đã làm sạch."""
    cleaned = clean(text)
    if len(cleaned) != 12 or not cleaned.startswith("JT") or not cleaned[2:].isdigit():
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")
    return cleaned


def is_valid(code):
    """Mã (đã làm sạch, đúng dạng) có đúng chữ số kiểm tra không."""
    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    """List các mã sai (sai dạng hoặc sai chữ số kiểm tra) trong list chuỗi codes, giữ thứ tự, viết như người dùng gõ
    nhưng đã bỏ khoảng trắng hai đầu. Đệ quy, không vòng lặp."""
    if not codes:
        return []
    head = codes[0].strip()
    tail_invalid = invalid_codes(codes[1:])
    try:
        norm = normalize(head)
        if not is_valid(norm):
            return [head] + tail_invalid
        return tail_invalid
    except ValueError:
        return [head] + tail_invalid


def receive(parcels, code_text, name):
    """Nhận đơn mới vào cuối danh sách, trả về đơn. Lỗi (danh sách giữ nguyên): lỗi của normalize,
    "Mã vận đơn sai chữ số kiểm tra", "Mã <MÃ> đã được nhận", "Người nhận không được để trống"."""
    norm_code = normalize(code_text)
    if not is_valid(norm_code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")
    if any(p[0] == norm_code for p in parcels):
        raise ValueError(f"Mã {norm_code} đã được nhận")
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Người nhận không được để trống")
    new_parcel = [norm_code, clean_name]
    parcels.append(new_parcel)
    return new_parcel