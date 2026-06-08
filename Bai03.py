import sys

available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0
MAX_SEATS = 50

def calculate_ticket_price(quantity: int, ticket_class: int) -> float:
    if ticket_class == 1:
        price_per_seat = BASE_PRICE
    else:
        price_per_seat = BASE_PRICE * 1.5
        
    subtotal = quantity * price_per_seat
    fee = subtotal * 0.05
    return subtotal + fee

def process_booking(quantity: int, total_price: float) -> bool:
    global available_seats, flight_revenue
    if quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn [{available_seats}] chỗ trống.")
        return False
        
    available_seats -= quantity
    flight_revenue += total_price
    return True

def process_refund(quantity: int) -> float:
    global available_seats, flight_revenue
    if available_seats + quantity > MAX_SEATS:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return -1.0
        
    refund_amount = quantity * (BASE_PRICE * 0.8)
    available_seats += quantity
    flight_revenue -= refund_amount
    return refund_amount

def print_flight_report():
    """
    In ra tình trạng chi tiết của chuyến bay VN2026.
    Bao gồm thông tin về sức chứa, số ghế đã đặt, số ghế trống và tổng doanh thu hiện tại.
    """
    global available_seats, flight_revenue
    booked_seats = MAX_SEATS - available_seats
    print("--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: {MAX_SEATS}")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")

def main():
    while True:
        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        if choice == "1":
            print("--- ĐẶT VÉ MÁY BAY ---")
            try:
                quantity = int(input("Nhập số lượng vé: "))
                if quantity <= 0:
                    print("Lỗi: Số lượng vé phải lớn hơn 0.")
                    continue
                    
                ticket_class = int(input("Chọn hạng vé (1: Economy, 2: Business): "))
                if ticket_class not in [1, 2]:
                    print("Lỗi: Hạng vé không hợp lệ. Vui lòng chọn 1 hoặc 2.")
                    continue
                
                if quantity > available_seats:
                    print(f"Rất tiếc, chuyến bay chỉ còn [{available_seats}] chỗ trống.")
                    continue
                    
                total_payment = calculate_ticket_price(quantity, ticket_class)
                class_name = "Economy" if ticket_class == 1 else "Business"
                base_class_price = BASE_PRICE if ticket_class == 1 else BASE_PRICE * 1.5
                subtotal = quantity * base_class_price
                fee = subtotal * 0.05
                
                print("-> Xác nhận đặt chỗ:")
                print(f"Số lượng: {quantity} | Hạng: {class_name}")
                print(f"Tạm tính: ${subtotal:.1f}")
                print(f"Phí dịch vụ (5%): ${fee:.1f}")
                print(f"Tổng thanh toán: ${total_payment:.1f}")
                
                if process_booking(quantity, total_payment):
                    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")
            except ValueError:
                print("Lỗi: Vui lòng nhập đúng định dạng số.")
                
        elif choice == "2":
            print("--- HỦY VÉ & HOÀN TIỀN ---")
            try:
                quantity = int(input("Nhập số lượng vé muốn hủy: "))
                if quantity <= 0:
                    print("Lỗi: Số lượng vé hủy phải lớn hơn 0.")
                    continue
                    
                refund_result = process_refund(quantity)
                if refund_result != -1.0:
                    print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_result:.1f} (80% giá cơ bản).")
                    print(f"Ghế trống hiện tại: {available_seats}")
            except ValueError:
                print("Lỗi: Vui lòng nhập đúng định dạng số.")
                
        elif choice == "3":
            print_flight_report()
            
        elif choice == "4":
            print("Cảm ơn bạn đã sử dụng hệ thống SkyBooking. Tạm biệt!")
            sys.exit()
            
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại từ 1 đến 4.")

if __name__ == "__main__":
    main()