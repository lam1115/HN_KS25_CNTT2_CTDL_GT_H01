# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên: Vũ Trần Lâm**
- **Lớp: CNNT2**
- **Link repository: https://github.com/lam1115/HN_KS25_CNTT2_CTDL_GT_H01**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini): ChatGPT**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng: https://chatgpt.com/share/6b2395d2-0210-83ec-9804-bd028c89b7b0**

## 4.6. Đơn giặt rời hàng chờ

> Chấm trực tiếp trên file cleanpro/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file cleanpro/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                                                                                                                                        [100%]
======================================================================================= warnings summary =======================================================================================
..\..\..\..\AppData\Local\Programs\Python\Python314\Lib\site-packages\anyio\pytest_plugin.py:14
  C:\Users\admin\AppData\Local\Programs\Python\Python314\Lib\site-packages\anyio\pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
2 passed, 1 warning in 0.01s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("DG-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có DG-111, đơn giặt đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng DG-111, DG-222, DG-333; đơn giặt cuối rời hàng, sau đó thêm DG-444
   roi_hang trả True; to_list() = ['DG-111', 'DG-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm DG-444: to_list() = ['DG-111', 'DG-222', 'DG-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng DG-111, DG-222; gọi roi_hang("DG-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['DG-111', 'DG-222']; size() = 2; head is None: False; tail is None: False

```

| Trường hợp                                              | Đúng/Sai so với Mục 4.6                                                                | Nếu Sai: chỗ sai |
| ------------------------------------------------------- | -------------------------------------------------------------------------------------- | ---------------- |
| TH1. Hàng rỗng                                          | Đúng: trả False, danh sách rỗng, size = 0, head và tail đều None.                      | Không có         |
| TH2. Hàng chỉ có 1 đơn giặt, đơn giặt đó rời hàng       | Đúng: trả True, danh sách rỗng, size = 0, head và tail đều None.                       | Không có         |
| TH3. Đơn giặt cuối rời hàng, sau đó thêm 1 đơn giặt mới | Đúng: sau khi xóa còn DG-111, DG-222; thêm DG-444 thành công và đúng thứ tự, size = 3. | Không có         |
| TH4. Mã đơn giặt không có trong hàng                    | Đúng: trả False và danh sách, size, head, tail không thay đổi.                         | Không có         |

### b) Độ phức tạp của roi_hang

| Bước                                                   | Độ phức tạp (xấu nhất) | Lý do (một câu)                                                                   |
| ------------------------------------------------------ | ---------------------- | --------------------------------------------------------------------------------- |
| Tìm node có giá trị value                              | O(n)                   | Có thể phải duyệt qua toàn bộ n node nếu value nằm cuối hàng hoặc không tồn tại.  |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)                   | Chỉ cần nối node đứng trước với node đứng sau và cập nhật head hoặc tail nếu cần. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang không giảm, vẫn là O(n), vì vẫn phải duyệt các node để tìm value. Danh sách liên kết đôi chỉ giúp thao tác gỡ node đã tìm được thực hiện thuận tiện trong O(1); thời gian tìm kiếm vẫn chiếm O(n).
