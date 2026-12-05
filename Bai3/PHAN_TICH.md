# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Kiểm tra mã vận đơn — 1. Kiểm tra một mã (`1`) | `str` (mã vận đơn cần kiểm tra) | `Mã <MÃ> hợp lệ.` hoặc `Mã <MÃ> sai chữ số kiểm tra.` | Sai dạng: `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`<br>Sai menu phụ: `Lựa chọn không hợp lệ.` |
| Kiểm tra mã vận đơn — 2. Tính chữ số kiểm tra (`2`) | `str` (9 chữ số đầu của mã vận đơn) | `Mã đầy đủ: JT<9 chữ số><chữ số kiểm tra>` | Không đủ/thừa 9 chữ số hoặc có ký tự không phải số: `Lỗi: Cần đúng 9 chữ số`<br>Sai menu phụ: `Lựa chọn không hợp lệ.` |
| Nhận đơn (`2`) | `str` (mã vận đơn), `str` (tên người nhận) | `Đã nhận <MÃ> cho <TÊN>. Có <N> đơn.` | Sai dạng: `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`<br>Sai chữ số kiểm tra: `Lỗi: Mã vận đơn sai chữ số kiểm tra`<br>Trùng mã: `Lỗi: Mã <MÃ> đã được nhận`<br>Người nhận rỗng: `Lỗi: Người nhận không được để trống` |
| Kiểm tra lô mã của đối tác (`3`) | `str` (các mã cách nhau bởi dấu phẩy `,`) | `Hợp lệ <a>/<n> mã.` và `Mã sai: <mã 1>, <mã 2>, ...` (nếu có mã sai) | Lô rỗng hoặc không có mã sai: không in dòng `Mã sai` |
| Xem đơn đã nhận (`4`) | Không có | `<STT>. <MÃ> \| <TÊN>` (mỗi đơn một dòng) | Danh sách rỗng: không in đơn nào |
| Thoát (`5`) / Menu chính | `str` (lựa chọn `1`–`5`) | `Đã đóng ca nhận hàng. Tạm biệt!` | Lựa chọn ngoài `1`–`5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách đơn `parcels = make_parcels()`.
2. Vào vòng lặp menu chính: gọi `show_menu()`, đọc `choice` (đã `.strip()`).
3. Bọc toàn bộ xử lý lựa chọn trong khối `try ... except ValueError as err:` để in `Lỗi: {err}` và tiếp tục vòng lặp nếu có dữ liệu sai.
4. Nếu `choice == "1"`: gọi `check_menu()`:
   - In menu phụ, đọc `sub_choice` (đã `.strip()`).
   - Nếu `"1"`: đọc mã, gọi `normalize()`, kiểm tra `is_valid()` rồi in kết quả hợp lệ hoặc sai chữ số kiểm tra.
   - Nếu `"2"`: đọc 9 chữ số đầu, gọi `check_digit()`, in `Mã đầy đủ: JT...`.
   - Khác `"1"` và `"2"`: in `Lựa chọn không hợp lệ.`.
5. Nếu `choice == "2"`: đọc mã và tên người nhận, gọi `receive(parcels, code_text, name)`, in thông báo nhận thành công và số lượng đơn.
6. Nếu `choice == "3"`: đọc chuỗi lô mã, tách theo dấu phẩy (bỏ phần tử rỗng), gọi `invalid_codes(codes)`, in `Hợp lệ <a>/<n> mã.` và in `Mã sai: ...` nếu danh sách mã sai không rỗng.
7. Nếu `choice == "4"`: in từng đơn theo định dạng `<STT>. <MÃ> | <TÊN>`.
8. Nếu `choice == "5"`: in `Đã đóng ca nhận hàng. Tạm biệt!` và `break` khỏi vòng lặp.
9. Lựa chọn khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| clean | `text == ""` -> trả về `""` | Xét ký tự đầu `text[0]`; nếu là `" "` hoặc `"-"` thì trả về `clean(text[1:])`, ngược lại trả về `text[0].upper() + clean(text[1:])` | Mỗi lần gọi đệ quy cắt `text[1:]` làm độ dài chuỗi giảm 1 cho tới khi rỗng (`""`) |
| luhn_sum | `digits == ""` -> trả về `0` | Lấy chữ số cuối `digits[-1]`, tính giá trị (gấp đôi và trừ 9 nếu `> 9` khi `double=True`, hoặc giữ nguyên khi `double=False`), cộng với `luhn_sum(digits[:-1], not double)` | Mỗi lần gọi đệ quy cắt `digits[:-1]` làm độ dài chuỗi giảm 1 cho tới khi rỗng (`""`) |
| invalid_codes | `codes == []` -> trả về `[]` | Lấy `head = codes[0].strip()`, gọi đệ quy `tail = invalid_codes(codes[1:])`, thêm `head` vào trước `tail` nếu `head` lỗi dạng hoặc sai chữ số kiểm tra, ngược lại trả về `tail` | Mỗi lần gọi đệ quy cắt `codes[1:]` làm số phần tử của list giảm 1 cho tới khi rỗng (`[]`) |

Chạy tay luhn_sum("8402193752", False):

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
|---|---|---|---|
| 1 | 2 | Không (`False`) | 2 |
| 2 | 5 | Có (`True`) | 1 (`5 * 2 = 10 -> 10 - 9 = 1`) |
| 3 | 7 | Không (`False`) | 7 |
| 4 | 3 | Có (`True`) | 6 (`3 * 2 = 6`) |
| 5 | 9 | Không (`False`) | 9 |
| 6 | 1 | Có (`True`) | 2 (`1 * 2 = 2`) |
| 7 | 2 | Không (`False`) | 2 |
| 8 | 0 | Có (`True`) | 0 (`0 * 2 = 0`) |
| 9 | 4 | Không (`False`) | 4 |
| 10 | 8 | Có (`True`) | 7 (`8 * 2 = 16 -> 16 - 9 = 7`) |
| 11 | (rỗng) | — | 0 |

## 4. Chi phí chép chuỗi khi cắt text[1:]

- Với chuỗi đầu vào dài $n$, mỗi lần gọi `clean(text[1:])` tạo một chuỗi mới ngắn hơn 1 ký tự nên tốn lần lượt $n - 1, n - 2, \dots, 1, 0$ phép chép ký tự.
- Tổng số ký tự phải chép là $\frac{n(n - 1)}{2}$.
- Độ phức tạp thời gian (và chi phí chép chuỗi) theo Big-O là $\mathcal{O}(n^2)$.
