product_list = [
    {"product_id": "SP001", "product_name": "Ao polo nam", "price": 299000, "quantity": 20, "sold": 5},
    {"product_id": "SP002", "product_name": "Quan kaki nam", "price": 399000, "quantity": 8, "sold": 3},
    {"product_id": "SP003", "product_name": "Vay cong so nu", "price": 459000, "quantity": 3, "sold": 7}
]

while True:

    print("""===== HE THONG VAN HANH CUA HANG YODY =====")
                    1. Hien thi danh sach san pham")
                    2. Ban san pham")
                    3. Nhap them hang")
                    4. Bao cao doanh thu")
                    5. Thoat
""")

    chon = input("Nhap lua chon: ")

    match chon:

        case "1":
            for p in product_list:

                if p["quantity"] == 0:
                    tt = "Het hang"
                elif p["quantity"] <= 5:
                    tt = "Sap het hang"
                else:
                    tt = "Con hang"

                print(
                    p["product_id"],
                    p["product_name"],
                    p["price"],
                    p["quantity"],
                    p["sold"],
                    tt
                )

        case "2":
            ma = input("Nhap ma san pham: ").strip().upper()
            sl = input("Nhap so luong mua: ")

            if not sl.isdigit() or int(sl) <= 0:
                print("So luong mua khong hop le")
                continue

            tim = False

            for p in product_list:
                if p["product_id"] == ma:
                    tim = True

                    if int(sl) > p["quantity"]:
                        print("So luong trong kho khong du de ban")
                    else:
                        p["quantity"] -= int(sl)
                        p["sold"] += int(sl)
                        print("Thanh tien:", int(sl) * p["price"])
                    break

            if tim == False:
                print("Khong tim thay san pham can ban")

        case "3":
            ma = input("Nhap ma san pham: ").strip().upper()
            sl = input("Nhap so luong nhap: ")

            if not sl.isdigit() or int(sl) <= 0:
                print("So luong nhap kho khong hop le")
                continue

            tim = False

            for p in product_list:
                if p["product_id"] == ma:
                    p["quantity"] += int(sl)
                    tim = True
                    print("Nhap kho thanh cong")
                    break

            if tim == False:
                print("Khong tim thay san pham can nhap kho")

        case "4":
            tong = 0
            max_ban = 0
            ten = ""

            for p in product_list:
                dt = p["price"] * p["sold"]
                tong += dt

                print(p["product_name"], "- Da ban:", p["sold"], "- Doanh thu:", dt)

                if p["sold"] > max_ban:
                    max_ban = p["sold"]
                    ten = p["product_name"]

            if tong == 0:
                print("Chua co doanh thu phat sinh")
            else:
                print("Tong doanh thu:", tong)
                print("San pham ban chay nhat:", ten)

        case "5":
            print("Thoat chuong trinh")
            break

        case _:
            print("Lua chon khong hop le")