"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""

from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    # HOAN_THIEN
    queue = LinkedQueue()

    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)

    assert queue.roi_hang(3) is True

    queue.enqueue(4)

    assert queue.dequeue() == 1
    assert queue.dequeue() == 2
    assert queue.dequeue() == 4


def test_roi_don_giat_dau_hang():
    # HOAN_THIEN
    queue = LinkedQueue()

    queue.enqueue(1)
    queue.enqueue(2)

    result = queue.roi_hang(1)

    assert result is True
    assert queue.dequeue() == 2
