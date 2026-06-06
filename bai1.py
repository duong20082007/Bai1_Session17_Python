raw_logs = []
processed_logs = []

def clean_and_load_logs():
    global raw_logs
    
    print("--- NẠP DỮ LIỆU LOG ---")
    raw_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ").strip()
    
    if not raw_input:
        print("Dữ liệu nhập vào trống!")
        return

    delete_map = str.maketrans('', '', '!@#$')
    
    cleaned_string = raw_input.translate(delete_map)
    raw_logs = []

    for log in cleaned_string.split(';'):  
        if log.strip() != "":             
            raw_logs.append(log.strip())
    
    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")


def filter_critical_logs():
    global raw_logs, processed_logs
    
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return
        
    print("--- LỌC CẢNH BÁO ---")
    
    processed_logs = [log for log in raw_logs if "error" in log.lower() or "critical" in log.lower()]
    
    if not processed_logs:
        print("Hệ thống an toàn, không tìm thấy cảnh báo mức độ cao nào.")
    else:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
        for log in processed_logs:
            print(f"- {log}")

def mask_ip_addresses():
    global raw_logs, processed_logs
    
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return []
        
    if not processed_logs:
        print("Không có log cảnh báo nào cần mã hóa. Vui lòng chạy chức năng 2.")
        return []

    print("--- MÃ HÓA IP ---")
    masked_results = []
    
    for log in processed_logs:
        words = log.split()
        masked_words = []
        
        for word in words:
            if word.count('.') == 3:
                parts = word.split('.')
                masked_ip = f"{parts[0]}.{parts[1]}.*.*"
                masked_words.append(masked_ip)
            else:
                masked_words.append(word)
                
        masked_log_line = " ".join(masked_words)
        masked_results.append(masked_log_line)
        
    print("Báo cáo log an toàn:")
    for index, masked_log in enumerate(masked_results, start=1):
        print(f"{index}. {masked_log}")
        
    return masked_results

def main():
    while True:
        print("============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        match choice:
            case '1':
                clean_and_load_logs()
            case '2':
                filter_critical_logs()
            case '3':
                mask_ip_addresses()
            case '4':
                print("Hệ thống đã đóng. Cảm ơn bạn!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

main()