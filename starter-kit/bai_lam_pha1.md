# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên: Vũ Trần Lâm**
- **Lớp: CNNT2**
- **Link repository:**
- **Hệ điều hành (Windows/macOS):**
- **Phiên bản Python (gõ `python --version`):**

## 4.1. Phân tích độ phức tạp

| Hàm          | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                        |
| ------------ | -------------------------------- | ---------------------------------------------------------------------- |
| tim_don_giat | O(n)                             | Trường hợp ở cuối danh sách hoặc không có trong danh sách              |
| loc_trung    | O(n)                             | Phải quét toàn bộ mảng để tìm xem phần tử có trong danh sách hay không |
| goi_het      | O(n)                             | Chạy từ đầu đến cuối đến khi hết phần tử                               |

## 4.2. Hàng đơn giặt chờ giặt

> Chấm trực tiếp trên file cleanpro/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch nhận đồ có nút Hoàn tác

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [x] huy_nhan
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [x] hoan_tac đẩy thao tác vào \_lam_lai
- [x] lam_lai
- [x] dat_nhan, huy_nhan xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file cleanpro/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
- "ABBA" (độ dài chẵn): gây lỗi vì đệ quy đi đến chuỗi rỗng.
- "RADAR" (độ dài lẻ): chạy được vì đệ quy dừng ở chuỗi có một ký tự.

```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range

```

### b) Nguyên nhân

Trường hợp cơ sở cũ chỉ xử lý chuỗi có độ dài bằng 1. Với mã đối xứng có độ dài chẵn, đệ quy tiếp tục đến chuỗi rỗng nhưng hàm vẫn truy cập ma[0] hoặc ma[-1], nên phát sinh lỗi IndexError.
