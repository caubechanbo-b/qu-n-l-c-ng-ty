csdl={}
while True:
    print("1-Hiển thỉ CSDL.")
    print("2-Thêm CSDL.")
    print("3-Sửa CSDL.")
    print("4-Xóa CSDL.")
    print("5-Thoát")
    p=(input("Mời chọn:")).strip()
    if p=="1":
        if not csdl:
           print("CSDL trống")
        else:
           print(f"{'Mã GEN':<20} | {'Họ và Tên':<20} | {'Bộ Phận':<20}")
           print("-"*66)
           for i, (j,k) in csdl.items():
               print(f"{i:<20} | {j:<20} | {k:<20}")
    elif p=="2":
        while True:
            ma=input("Nhập Mã GEN: ").strip()
            if not ma:
                print("Mã GEN không được để trống")
            elif ma in csdl:
                print("KHÔNG thể thêm(Mã đã tồn tại)")
            else:
                ten=input("Nhập Họ và Tên: ")
                bp=input("Nhập Bộ Phận: ")
                csdl[ma]=[ten, bp]
                print("Đã thêm thành công")
            q=input("Nhập 0 để về menu").strip()
            if q=="0":
                break
    elif p=="3":
        while True:
            ma=input("Nhập Mã GEN: ").strip()
            if ma in csdl:
                ten=input("Nhập Họ và Tên: ")
                bp=input("Nhập Bộ Phận: ")
                csdl[ma]=[ten, bp]
                print("Đã sửa thành công")
            else:
                print("Mã GEN chưa tồn tại")
            q=input("Nhập 0 để về menu").strip()
            if q=="0":
                break
    elif p=="4":
        while True:
            ma=input("Nhập Mã GEN: ").strip()
            if ma in csdl:
                del csdl[ma]
                print("Đã xóa thành công")
            else:
                print("Mã GEN chưa tồn tại")
            q=input("Nhập 0 để về menu").strip()
            if q=="0":
                break
    elif p=="5":
        break
    else:
        print(f"{'-'*36}LỖI{'-'*36}")
    print()