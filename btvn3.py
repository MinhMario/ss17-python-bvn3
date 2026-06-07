from itertools import combinations

teams_list = []
match_schedule = []


def nhap_doi_tuyen():
    print("--- NHẬP DANH SÁCH ---")
    raw = input("Nhập các đội (cách nhau bởi dấu phẩy): ")
    global teams_list
    teams_list = []
    for team in raw.split(','):
        ten = team.strip().upper()
        if ten not in teams_list:
            teams_list.append(ten)
    print(f"Đã ghi nhận {len(teams_list)} đội: {teams_list}")


def tao_lich_thi_dau():
    print("--- LỊCH THI ĐẤU VÒNG BẢNG ---")
    global match_schedule
    if len(teams_list) < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return
    match_schedule = [f"{a} vs {b}" for a, b in combinations(teams_list, 2)]
    for i, tran in enumerate(match_schedule, 1):
        print(f"  {i}. {tran}")
    print(f"Tổng số trận đấu: {len(match_schedule)} trận.")


def tao_ma_tran_dau():
    print("--- MÃ TRẬN ĐẤU (MATCH ID) ---")
    if not match_schedule:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return
    for i, tran in enumerate(match_schedule, 1):
        doi_a, doi_b = tran.split(' vs ')
        ma_a = f"{doi_a[0:3]:X<3}"
        ma_b = f"{doi_b[0:3]:X<3}"
        match_id = f"M{i:02d}-{ma_a}-{ma_b}"
        print(f"  Trận {i} ({tran}) -> ID: {match_id}")


while True:
    print("\n============= ESPORTS MATCHMAKER =============")
    print("1. Nhập danh sách Đội tuyển")
    print("2. Tạo lịch thi đấu (Combinations)")
    print("3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)")
    print("4. Đóng hệ thống")
    print("==============================================")

    choice = input("Chọn chức năng (1-4): ").strip()

    match choice:
        case "1":
            nhap_doi_tuyen()
        case "2":
            tao_lich_thi_dau()
        case "3":
            tao_ma_tran_dau()
        case "4":
            print("Hệ thống đã đóng. Tạm biệt!")
            break
        case _:
            print("  Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 4.")