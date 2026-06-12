import logging

logging.basicConfig(
    filename = "tournament_app.log",
    filemode = "a",
    level = logging.DEBUG,
    format = "[%(asctime)s] - [%(levelname)s] - %(message)s"
)

matches = [
    {"match_id": "M01", "team_a": "T1",  "team_b": "GenG", "score_a": 2, "score_b": 1, "status": "Completed"},
    {"match_id": "M02", "team_a": "JDG", "team_b": "BLG",  "score_a": 0, "score_b": 0, "status": "Pending"}
]


def display_matches(match_list: list) -> None:
    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        logging.info("User viewed the match list.")
        return

    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(f"{'Mã trận':<10}| {'Đội A':<16}| {'Đội B':<16}| {'Tỷ số':<8}| Trạng thái")
    print("-" * 70)

    for match in match_list:
        try:
            score = f"{match['score_a']}-{match['score_b']}"
            print(f"{match['match_id']:<10}| {match['team_a']:<16}| {match['team_b']:<16}| {score:<8}| {match['status']}")
        except KeyError as error:
            logging.error(f"Missing key in match data: {error}")
            print(f"  [Lỗi dữ liệu trận {match.get('match_id', '?')}]: thiếu trường {error}")

    logging.info("User viewed the match list.")


def add_match(match_list: list) -> None:
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")

    match_id = input("Nhập mã trận đấu: ").strip()

    if not match_id:
        print("Mã trận đấu không được để trống.")
        logging.warning(
            "User tried to add a match with empty match ID."
        )
        return

    if match_id in [match["match_id"] for match in match_list]:
        print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
        logging.warning(
            f"Match ID {match_id} already exists."
        )
        return

    team_a = input("Nhập tên Đội A: ").strip()

    if not team_a:
        print("Tên đội không được để trống.")
        logging.warning(
            "User tried to add a match with empty team name."
        )
        return

    team_b = input("Nhập tên Đội B: ").strip()

    if not team_b:
        print("Tên đội không được để trống.")
        logging.warning(
            "User tried to add a match with empty team name."
        )
        return

    match_list.append(
        {
            "match_id": match_id,
            "team_a": team_a,
            "team_b": team_b,
            "score_a": 0,
            "score_b": 0,
            "status": "Pending"
        }
    )

    print(f"\nThành công: Đã thêm trận đấu {match_id}.")
    logging.info(
        f"Match {match_id} added successfully"
    )


def input_valid_score(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            score = int(raw)
            if score < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {score}")
                continue
            return score
        except ValueError as error:
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: {error}")


def update_score(match_list: list) -> None:
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")
    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()

    target_match = None
    for match in match_list:
        if match["match_id"] == match_id:
            target_match = match
            break

    if target_match is None:
        print(f"Không tìm thấy trận đấu mang mã {match_id}.")
        logging.warning(f"User tried to update non-existing match {match_id}")
        return

    print(f"\nTrận đấu: {target_match['team_a']} vs {target_match['team_b']} ({target_match['status']})")

    score_a = input_valid_score("Nhập điểm Đội A: ")
    score_b = input_valid_score("Nhập điểm Đội B: ")

    if score_a == 0 and score_b == 0:
        confirm = input("Tỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ").strip().lower()
        new_status = "Completed" if confirm == "y" else "Pending"
    else:
        new_status = "Completed"

    target_match["score_a"] = score_a
    target_match["score_b"] = score_b
    target_match["status"]  = new_status

    print(f"\nThành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logging.info(f"Match {match_id} score updated successfully")


def determine_winner(match: dict) -> str:
    if match["status"] != "Completed":
        return "Not Started"
    if match["score_a"] > match["score_b"]:
        return match["team_a"]
    if match["score_b"] > match["score_a"]:
        return match["team_b"]
    return "Draw"


def generate_report(match_list: list) -> None:
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")

    completed_matches = [m for m in match_list if m["status"] == "Completed"]

    if not completed_matches:
        print("Chưa có trận đấu nào hoàn thành.")
        print("Tổng số trận đã hoàn thành: 0")
        logging.info("User generated tournament report.")
        return

    for match in completed_matches:
        try:
            winner = determine_winner(match)
            print(f"{match['match_id']}: {match['team_a']} {match['score_a']}-{match['score_b']} {match['team_b']} | Kết quả: {winner}")
        except KeyError as error:
            logging.error(f"Missing key when generating report: {error}")
            print(f"  [Lỗi dữ liệu trận {match.get('match_id', '?')}]: thiếu trường {error}")

    print(f"\nTổng số trận đã hoàn thành: {len(completed_matches)}")
    logging.info("User generated tournament report.")


def main() -> None:
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu & Kết quả")
        print("2. Thêm trận đấu mới")
        print("3. Cập nhật tỷ số trận đấu")
        print("4. Báo cáo thống kê")
        print("5. Thoát chương trình")
        print("=====================================================")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_matches(matches)
        elif choice == "2":
            add_match(matches)
        elif choice == "3":
            update_score(matches)
        elif choice == "4":
            generate_report(matches)
        elif choice == "5":
            print("Hệ thống đã đóng. Tạm biệt!")
            logging.info("System closed by user.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")
            logging.warning("Invalid menu choice selected.")


main()
