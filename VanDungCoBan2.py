# Code cũ
"""
# Dữ liệu từ API: (Tên, Số trận, MMR)
data = [
    ("Levi", 120, 2500),      # Dữ liệu chuẩn
    ("SofM", 150),            # Lỗi API: Bị thiếu mất trường MMR (Tuple chỉ có 2 phần tử)
    ("Optimus", 100, "N/A")   # Lỗi dữ liệu: Điểm MMR bị ghi chữ "N/A"
]

# Hàm xử lý dồn cục, không có cơ chế bẫy lỗi
def process(ds):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    for p in ds:
        t = p[0]
        m = p[1]
        r = p[2]  # Lấy điểm MMR
        
        # Tính toán tiền thưởng
        b = (m * 10) + (int(r) * 0.5)
        print("Tuyển thủ", t, "nhận được", b, "RP")

# Chạy hệ thống
process(data)
"""

#1. Chương trình in ra lỗi IndexError: tuple index out of range ở dòng r = p[2] vì bản ghi của "SofM" bị thiếu phần tử (chỉ có 2 phần tử ở index 0 và 1). Khi cố tình truy cập vào chỉ mục p[2] không tồn tại, Python sẽ ném ra ngoại lệ này và làm sập chương trình.
#2. Nếu sửa dữ liệu của "SofM" để chạy tiếp, chương trình sẽ sập tại dòng ép kiểu "int(r)" khi xử lý đến "Optimus". Tên lỗi in ra trên Console sẽ là ValueError vì hàm int() không thể chuyển đổi chuỗi chữ "N/A" thành số nguyên được.
#3. Kỹ năng Debug: Lệnh print("Đang xử lý:", p) đặt ngay đầu vòng lặp giúp ta biết chính xác bản ghi dữ liệu của tuyển thủ nào đang được xử lý dở dang ngay trước khi chương trình bị crash, từ đó khoanh vùng dữ liệu "bẩn" cực kỳ nhanh chóng.
#4. Đánh giá đặt tên biến: Các biến ds, p, t, m, r, b vi phạm nghiêm trọng Clean Code vì quá ngắn và vô nghĩa. Nên đổi tên thành: player_records (danh sách), record (bản ghi), player_name (tên), matches (số trận), mmr (điểm MMR), bonus_rp (tiền thưởng).


# Dữ liệu đổ về từ API (Hỗn hợp dữ liệu chuẩn và dữ liệu bẩn)
player_records = [
    ("Levi", 120, 2500),       # Dữ liệu chuẩn
    ("SofM", 150),             # Lỗi API: Thiếu trường MMR (Gây lỗi IndexError)
    ("Optimus", 100, "N/A"),   # Lỗi dữ liệu: MMR là chữ "N/A" (Gây lỗi ValueError)
]

def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)

def process_rewards_system(records: list):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in records:
        try:
            player_name = record[0] 
            matches = int(record[1])
            mmr_raw = record[2]
            mmr = int(mmr_raw)
            bonus_rp = calculate_bonus(matches, mmr)
            print(f"Tuyển thủ {player_name} nhận được {bonus_rp} RP")
            
        except IndexError:
            print(f"{player_name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue
            
        except ValueError:
            print(f"{player_name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue
            
    print("--- HOÀN TẤT ---")

process_rewards_system(player_records)