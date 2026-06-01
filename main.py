delivery_note = ""
sender_phone = ""
receiver_phone = ""


def validate_not_empty(value, field_name):
    if value.strip() == "":
        print(f"{field_name} không được bỏ trống")
        return False
    return True


def normalize_name(name):
    return name.strip().title()


def normalize_address(address):
    return " ".join(address.split())


def validate_phone(phone):
    if not phone.isdigit():
        print("Số điện thoại không hợp lệ")
        return False

    if len(phone) != 10:
        print(
            "Số điện thoại không hợp lệ: "
            "Số điện thoại phải có đúng 10 ký tự"
        )
        return False

    return True


def mask_phone(phone):
    return phone[:3] + "*" * 5 + phone[-2:]


def normalize_order_code(order_code):
    order_code = order_code.strip().upper()

    order_code = "-".join(order_code.split())

    if not order_code.startswith("GRAB-"):
        order_code = "GRAB-" + order_code

    return order_code


while True:

    print("\n===== GRAB EXPRESS =====")
    print("1. Nhập đơn hàng")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại")
    print("4. Tìm kiếm và thay thế ghi chú")
    print("5. Thoát")

    choice = input("Chọn chức năng: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice == 1:

        sender_name = input("Tên người gửi: ")
        sender_phone = input("SĐT người gửi: ")
        pickup_address = input("Địa chỉ lấy hàng: ")

        receiver_name = input("Tên người nhận: ")
        receiver_phone = input("SĐT người nhận: ")
        delivery_address = input("Địa chỉ giao hàng: ")

        delivery_note = input("Ghi chú giao hàng: ")

        fields = [
            (sender_name, "Tên người gửi"),
            (sender_phone, "SĐT người gửi"),
            (pickup_address, "Địa chỉ lấy hàng"),
            (receiver_name, "Tên người nhận"),
            (receiver_phone, "SĐT người nhận"),
            (delivery_address, "Địa chỉ giao hàng"),
            (delivery_note, "Ghi chú giao hàng")
        ]

        is_valid = True

        for value, field_name in fields:
            if not validate_not_empty(value, field_name):
                is_valid = False

        if not is_valid:
            continue

        sender_name = normalize_name(sender_name)
        receiver_name = normalize_name(receiver_name)

        pickup_address = normalize_address(pickup_address)
        delivery_address = normalize_address(delivery_address)

        delivery_note = delivery_note.strip()

        print("\n===== BÁO CÁO =====")

        print("Người gửi:", sender_name)
        print("Người nhận:", receiver_name)

        print("Địa chỉ lấy hàng:", pickup_address)
        print("Địa chỉ giao hàng:", delivery_address)

        print("Ghi chú:", delivery_note)

        print("Độ dài ghi chú:", len(delivery_note))
        print("Số lượng từ:", len(delivery_note.split()))

        print("Chữ thường:", delivery_note.lower())
        print("Chữ hoa:", delivery_note.upper())

    elif choice == 2:

        order_code = input("Nhập mã đơn hàng: ")

        if not validate_not_empty(order_code, "Mã đơn hàng"):
            continue

        normalized_code = normalize_order_code(order_code)

        print("\nMã đơn ban đầu:", order_code)
        print("Mã đơn chuẩn hóa:", normalized_code)

    elif choice == 3:

        if validate_phone(sender_phone):
            print("SĐT người gửi:", mask_phone(sender_phone))

        if validate_phone(receiver_phone):
            print("SĐT người nhận:", mask_phone(receiver_phone))

    elif choice == 4:

        if delivery_note.strip() == "":
            print("Chưa có ghi chú giao hàng để tìm kiếm")
            continue

        keyword = input("Từ khóa cần tìm: ").strip()
        replace_word = input("Từ khóa thay thế: ").strip()

        if keyword == "":
            print("Từ khóa không được bỏ trống")
            continue

        count = delivery_note.count(keyword)

        if count == 0:
            print("Không tìm thấy từ khóa")
        else:

            new_note = delivery_note.replace(
                keyword,
                replace_word
            )

            print("Số lần xuất hiện:", count)

            print("\nGhi chú sau khi thay thế:")
            print(new_note)

    elif choice == 5:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")