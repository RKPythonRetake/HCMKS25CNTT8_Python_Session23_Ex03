import os

def create_aviation_log_dir(dir_name: str = "aviation_logs") -> None:
    print("----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")
    if not os.path.exists(dir_name):
        print(f"[SYSTEM] Thư mục '{dir_name}' chưa tồn tại. Đang tiến hành khởi tạo...")
        os.mkdir(dir_name)
        print("[SYSTEM] Tạo thư mục thành công!")
    else:
        print("Thư mục đã tồn tại, bỏ qua bước khởi tạo")