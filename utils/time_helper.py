import datetime

def calculate_and_display_eta(flight_list: list) -> None:
    print("----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    flight_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()

    target_flight = None
    for flight in flight_list:
        if flight["flight_id"] == flight_id:
            target_flight = flight
            break

    if not target_flight:
        print("Lỗi: Không tìm thấy mã chuyến bay này trong hệ thống!")
        return

    depart_time = datetime.datetime.strptime(target_flight["depart_time"], "%Y-%m-%d %H:%M:%S")
    eta_time = depart_time + datetime.timedelta(minutes=target_flight["duration_min"])

    print(f"-> Chuyến bay {flight_id} cất cánh lúc: {target_flight['depart_time']}")
    print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta_time.strftime('%Y-%m-%d %H:%M:%S')}")