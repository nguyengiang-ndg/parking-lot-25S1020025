PHI_MOI_GIO = 6000
SUC_CHUA = 3
GIA_CO_BAN = {"xe_may": 3000, "o_to": 20000}
bai_xe = []  # mỗi xe: {"bien_so": ..., "loai": ..., "gio_vao": ...}

def gui_xe(bien_so, loai, gio_vao):
    if len(bai_xe) >= SUC_CHUA:
        return False
    if loai not in GIA_CO_BAN:
        return False
    for xe in bai_xe:
        if xe["bien_so"] == bien_so:
            return False
    bai_xe.append({"bien_so": bien_so, "loai": loai, "gio_vao": gio_vao})
    return True

def xem_bai_xe():
    for xe in bai_xe:
        print(f"Biển số: {xe['bien_so']} - Loại: {xe['loai']} - Giờ vào: {xe['gio_vao']}h")
    return SUC_CHUA - len(bai_xe)

def lay_xe(bien_so, gio_ra):
    if not (0 <= gio_ra <= 23):
        return -1
    for xe in bai_xe:
        if xe["bien_so"] == bien_so:
            if gio_ra < xe["gio_vao"]:
                return -1
            so_gio = gio_ra - xe["gio_vao"]
            phi = GIA_CO_BAN[xe["loai"]]
            if so_gio > 2:
                phi += (so_gio - 2) * PHI_MOI_GIO
            bai_xe.remove(xe)
            return phi
    return -1

if __name__ == "__main__":
    print("Quản lý nhà gửi xe")

    assert gui_xe("75A-12345", "o_to", 8) is True
    assert gui_xe("75F1-6789", "xe_may", 9) is True
    assert gui_xe("75A-12345", "o_to", 10) is False
    assert gui_xe("75B-99999", "xe_dap", 10) is False
    assert gui_xe("75G1-1111", "xe_may", 10) is True
    assert gui_xe("75H1-2222", "xe_may", 11) is False
    bai_xe.clear()

    assert xem_bai_xe() == 3
    gui_xe("75A-12345", "o_to", 8)
    gui_xe("75F1-6789", "xe_may", 9)
    assert xem_bai_xe() == 1
    bai_xe.clear()

    assert lay_xe("75A-99999", 12) == -1
    gui_xe("75A-12345", "o_to", 8)
    gui_xe("75F1-6789", "xe_may", 9)
    assert lay_xe("75A-12345", 7) == -1
    assert len(bai_xe) == 2
    assert lay_xe("75F1-6789", 11) == 3000
    assert lay_xe("75A-12345", 12) == 32000
    assert len(bai_xe) == 0