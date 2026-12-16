GIA_TRANG = 200
TRANG_TOI_DA = 20
giay_con = 30

hang_doi = []     # mỗi lệnh in: {"ma_sv": ..., "so_trang": ...}, theo thứ tự gửi


def gui_lenh_in(ma_sv, so_trang):
    # Kiểm tra số trang hợp lệ
    if not isinstance(so_trang, int) or not (1 <= so_trang <= TRANG_TOI_DA):
        return False

    # Kiểm tra sinh viên đã có lệnh chờ
    for lenh in hang_doi:
        if lenh["ma_sv"] == ma_sv:
            return False

    # Thêm lệnh vào cuối hàng đợi
    hang_doi.append({
        "ma_sv": ma_sv,
        "so_trang": so_trang
    })

    return True
def xem_hang_doi():
    # Tính tổng số trang và hiển thị từng lệnh
    tong_so_trang = 0

    for stt, lenh in enumerate(hang_doi, start=1):
        print(
            f"{stt}. Ma SV: {lenh['ma_sv']}, "
            f"So trang: {lenh['so_trang']}"
        )

        tong_so_trang += lenh["so_trang"]

    return tong_so_trang


def in_tiep():
    global giay_con

    # Kiểm tra hàng đợi có lệnh in không
    if len(hang_doi) == 0:
        return -1

    # Lấy lệnh in đầu tiên
    lenh_dau = hang_doi[0]
    so_trang = lenh_dau["so_trang"]

    # Kiểm tra số giấy còn lại
    if so_trang > giay_con:
        return -1

    # Tính tiền in
    tien_in = so_trang * GIA_TRANG

    # Xóa lệnh đầu tiên khỏi hàng đợi
    hang_doi.pop(0)

    # Trừ số giấy đã sử dụng
    giay_con -= so_trang

    return tien_in


if __name__ == "__main__":
    print("Hàng đợi in phòng máy")