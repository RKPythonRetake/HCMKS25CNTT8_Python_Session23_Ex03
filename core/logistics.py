import math

def display_flights_logistics(flight_list: list) -> None:
    print("----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    for index, flight in enumerate(flight_list, start=1):
        passengers = flight["passengers"]
        water_boxes = math.ceil(passengers / 10)
        print(f"{index}. Mã: {flight['flight_id']} | "
              f"Khởi hành: {flight['depart_time']} | "
              f"Số khách: {passengers:<3} | "
              f"Dự phòng: {water_boxes} thùng nước.")