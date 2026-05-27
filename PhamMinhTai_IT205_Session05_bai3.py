print("=== HE THONG IN SO DO CHO HOC ===")

so_phong = int(input("Nhap so luong phong hoc: "))

if so_phong <= 0:
    print("So luong phong hoc khong hop le")
else:
    for i in range(1, so_phong + 1):
        so_hang = int(input(f"\nNhap so hang ghe cua phong {i}: "))
        so_ghe = int(input(f"Nhap so ghe moi hang cua phong {i}: "))
        
        if so_hang > 10 or so_ghe > 10:
            print("Phong qua lon. Dung nhap du lieu")
            break
        
        if so_hang <= 0 or so_ghe <= 0:
            print("Du lieu phong hoc khong hop le. Bo qua phong nay")
            continue
        
        print(f"\n=== Phong {i} ===")
        for hang in range(so_hang):
            print("*" * so_ghe)