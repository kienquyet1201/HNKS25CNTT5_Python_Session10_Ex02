playlist = [
    "Shape of You",
    "Blinding Lights",
    "Perfect"
]

while True:
    print("\n========== MENU QUẢN LÝ DANH SÁCH PHÁT ==========")
    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và trích xuất danh sách")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
        continue
    if choice == "1":
        print("--- THÊM BÀI HÁT ---")
        print("1. Thêm vào cuối danh sách")
        print("2. Chèn vào vị trí cụ thể")
        sub_choice = input("Nhập lựa chọn: ")
        if not sub_choice.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
            continue
        song_name = input("Nhập tên bài hát: ")
        if sub_choice == "1":
            playlist.append(song_name)
            print("Thêm bài hát thành công.")
            print(f"Tổng số bài hát hiện tại: {len(playlist)}")
        elif sub_choice == "2":
            position = input("Nhập vị trí muốn chèn: ")
            if not position.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
                continue
            position = int(position)
            if position < 1 or position > len(playlist) + 1:
                print("Vị trí không hợp lệ.")
            else:
                playlist.insert(position - 1, song_name)
                print("Chèn bài hát thành công.")
                print(f"Tổng số bài hát hiện tại: {len(playlist)}")
        else:
            print("Lựa chọn không hợp lệ.")
    elif choice == "2":
        if len(playlist) == 0:
            print("Danh sách phát hiện đang trống!")
            continue

        print("--- DANH SÁCH PHÁT ---")

        for index, song in enumerate(playlist, start=1):
            print(f"{index}. {song}")

        print(f"\nTổng số bài hát: {len(playlist)}")
    elif choice == "3":
        if len(playlist) == 0:
            print("Danh sách phát hiện đang trống!")
            continue

        print("--- XÓA BÀI HÁT ---")
        print("1. Xóa theo tên")
        print("2. Xóa theo vị trí")
        sub_choice = input("Nhập lựa chọn: ")

        if not sub_choice.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
            continue
        if sub_choice == "1":

            song_name = input("Nhập tên bài hát cần xóa: ")

            if song_name in playlist:
                playlist.remove(song_name)
                print(f"Đã xóa bài hát {song_name} khỏi danh sách.")
            else:
                print("Không tìm thấy bài hát trong danh sách phát.")
        elif sub_choice == "2":
            position = input("Nhập vị trí cần xóa: ")
            if not position.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
                continue
            position = int(position)
            if position < 1 or position > len(playlist):
                print("Vị trí không hợp lệ.")
            else:
                removed_song = playlist.pop(position - 1)
                print(f"Đã xóa bài hát {removed_song} khỏi danh sách.")
        else:
            print("Lựa chọn không hợp lệ.")
    elif choice == "4":
        if len(playlist) == 0:
            print("Danh sách phát hiện đang trống!")
            continue
        print("--- SẮP XẾP & TRÍCH XUẤT ---")
        print("1. Sắp xếp A -> Z")
        print("2. Sắp xếp Z -> A")
        print("3. Hiển thị 3 bài hát đầu tiên")
        sub_choice = input("Nhập lựa chọn: ")
        if not sub_choice.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
            continue
        if sub_choice == "1":
            playlist.sort()
            print("Danh sách sau khi sắp xếp:")
            for index, song in enumerate(playlist, start=1):
                print(f"{index}. {song}")
        elif sub_choice == "2":
            playlist.sort(reverse=True)
            print("Danh sách sau khi sắp xếp:")
            for index, song in enumerate(playlist, start=1):
                print(f"{index}. {song}")
        elif sub_choice == "3":
            print("--- 3 BÀI HÁT ĐẦU TIÊN ---")
            first_three = playlist[:3]
            for index, song in enumerate(first_three, start=1):
                print(f"{index}. {song}")
        else:
            print("Lựa chọn không hợp lệ.")
    elif choice == "5":

        print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
        break
    else:
        print("Lựa chọn không hợp lệ.")