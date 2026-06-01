from datetime import datetime
import math

vehicle_list = [
    {
        "id": "V001",
        "plate": "30A-12345",
        "type": "Ô tô",
        "entry_time": "2026-05-01 08:15:00",
        "status" : 'parked'
    },
    {
        "id": "V002",
        "plate": "29H1-67890",
        "type": "Xe máy",
        "entry_time": "2026-06-01 09:30:00",
        "status" : 'parked'
    }
]

type_list = ['Ô tô' , 'Xe máy']

while True :
  choice = input("""\n====================================================
          QUAN LY BAI XE - SMART PARKING
====================================================
    1. Check-in (Đăng ký xe vào)
    2. Bao cao ton kho (Hien thi danh sach)
    3. Tim kiêm xe (Theo bien sô)
    4. Check-out (Xử lý xe ra & Tinh phí)
    5. Thoat chương trinh
====================================================
Nhập lựa chọn của bạn (1-5):_ """)
  
  if choice.strip() == '' :
    print("   Không được để trống")
    continue
  try:
    choice = int(choice)
  except ValueError :
    print("    Vui lòng nhập số nguyên")
    continue
  
  match choice :
    case 1 :
      while True :
        plate_new = input("Nhập biển số xe: ").strip().upper()
        if plate_new == '' :
          print("    KHÔNG ĐƯỢC ĐỂ TRỐNG")
          continue
        break
      
      found = False
      for item in vehicle_list :
        if item['plate'] == plate_new :
          print("Xe đã tồn tại trong bãi !")
          found = True
          break
        
      if not found :
        while True :
          type_new = input("Nhập loại xe: ").strip().capitalize()
          if type_new == '' :
            print("    KHÔNG ĐƯỢC ĐỂ TRỐNG")
            continue
          if type_new not in type_list :
            print("ERR-02:[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
            continue
          break
        
        new_id = 'V' + str(len(vehicle_list)+ 1).zfill(3)
        entry_time_new = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
      vehicle_list_new = {
        "id": new_id,
        "plate": plate_new,
        "type": type_new,
        "entry_time": entry_time_new,
        "status" : 'parked'
      }
      
      vehicle_list.append(vehicle_list_new)
      print(f"Đã thêm thành công xe {plate_new}")
    case 2 :
      if not vehicle_list :
        print("    Thông báo: Bãi xe hiện đang trống!")
        break
      
      print("\n======== DANH SÁCH XE TRONG BÃI ========")
      print(f'{"ID":<5} | {"Biển số xe":<10} | {"Loại xe":<8} | {"Giờ vào": <5}')
      print("----------------------------------------")
      for index , value in enumerate(vehicle_list) :
        time_to_enter = value['entry_time'].split(" ")[1].split(":")[0]
        print(f'{index+1:<5} | {value['plate']:<10} | {value['type']:<8} | {time_to_enter: <5}')
    case 3 :
      waint_continue = 'y'
      while waint_continue == 'y' :
        while True:
          search = input("Nhập biển số xe cần tìm: ").strip().upper()
          if search == '' :
            print("Không đc để trống")
            continue
          break
        
        check  = False 
        for index , value in enumerate(vehicle_list) :
          if value['plate'] == search :
            check = True
            print("\n======== DANH SÁCH XE TRONG BÃI ========")
            print(f'{"ID":<5} | {"Biển số xe":<10} | {"Loại xe":<8} | {"Giờ vào": <5}')
            print("----------------------------------------")
            print(f'{index+1:<5} | {value['plate']:<10} | {value['type']:<8} | {time_to_enter: <5}')
            break
        
        if not check :
          print(f"ERR-04 :[Lỗi]: Không tìm thấy biển số {search} trong hệ thống!")
        
        waint_continue = input("Bạn muốn tiếp tục tìm kiếm không (y/n): ").strip().lower()
    case 4 :
      waint_continue = 'y'
      while waint_continue == 'y' :
        while True:
          search = input("Nhập biển số xe ra: ").strip().upper()
          if search == '' :
            print("Không đc để trống")
            continue
          break
        
        check  = False 
        for index , value in enumerate(vehicle_list) :
          if value['plate'] == search :
            check = True
            time_out = datetime.now()
            time_in = datetime.strptime(value['entry_time'] , "%Y-%m-%d %H:%M:%S")
            
            parking_time = time_out - time_in
            
            if value['type'] == "Ô tô" :
              parking_hours =  math.ceil((parking_time.total_seconds() / 3600 ) * 10000)
            else :
              parking_hours = math.ceil((parking_time.total_seconds() / 3600 ) * 5000)
              
            print(f"     ->Phí gửi xe của {value['plate']} : {parking_hours} giờ là {parking_hours:,}đ")
            vehicle_list.pop(index)
            
            break
        
        if not check :
          print(f"ERR-04 :[Lỗi]: Không tìm thấy biển số {search} trong hệ thống!")
        
        waint_continue = input("Bạn muốn tiếp tục tìm kiếm không (y/n): ").strip().lower()
    case 5 :
      print('Thoát')
      break
    case _ :
      print("Vui lòng chọn chức năng từ 1 đến 5")
    
    