class Salesperson:
    def __init__(self, id, name, base_salary, sales_amount, commission_rate):
        self.id = id
        self.name = name
        self.base_salary = base_salary
        self.sales_amount = sales_amount
        self.commission_rate = commission_rate
        self.commission_amount = 0
        self.total_income = 0
        self.income_type = ""
        
        self.update_calculations()

    def update_calculations(self):
        """Tính toán lại tất cả các thông số thu nhập dựa trên dữ liệu hiện tại"""
        self.commission_amount = self.sales_amount * self.commission_rate / 100
        self.total_income = self.base_salary + self.commission_amount
        
        if self.total_income < 8000000:
            self.income_type = "Thấp"
        elif self.total_income < 15000000:
            self.income_type = "Trung bình"
        elif self.total_income < 30000000:
            self.income_type = "Khá"
        else:
            self.income_type = "Xuất sắc"


class SalespersonManager:
    def __init__(self):
        self.salespersons = []  

    def add_salesperson(self):
        while True:
            input_id = input("Nhập vào id nhân viên bán hàng: ").strip().upper()
            if not input_id:
                print("Id nhân viên bán hàng không được để trống!")
                continue
            
            id_exists = False
            for p in self.salespersons:
                if p.id == input_id:
                    print("Id nhân viên bán hàng đã tồn tại!")
                    id_exists = True
                    break
            if id_exists:
                continue
            break

        while True:
            input_name = input("Nhập vào tên nhân viên bán hàng: ").strip().title()
            if not input_name:
                print("Tên nhân viên không được để trống!")
                continue
            break

        while True:
            try:
                input_base_salary = input("Nhập vào lương cứng của nhân viên: ").strip()
                if not input_base_salary:
                    print("Lương cứng của nhân viên không được để trống")
                    continue
                input_base_salary = int(input_base_salary)
                if input_base_salary < 0:
                    print("Lương cứng của nhân viên phải lớn hơn hoặc bằng 0!")
                    continue
            except ValueError:
                print("Bạn cần nhập vào một số nguyên hợp lệ!")
                continue
            break

        while True:
            try:
                input_sales_amount = input("Nhập vào doanh số bán hàng: ").strip()
                if not input_sales_amount:
                    print("Doanh số bán hàng không được để trống")
                    continue
                input_sales_amount = int(input_sales_amount)
                if input_sales_amount < 0:
                    print("Doanh số bán hàng phải lớn hơn hoặc bằng 0!")
                    continue
            except ValueError:
                print("Bạn cần nhập vào một số nguyên hợp lệ!")
                continue
            break

        while True:
            try:
                input_commission_rate = input("Nhập vào tỉ lệ hoa hồng (%): ").strip()
                if not input_commission_rate:
                    print("Tỉ lệ hoa hồng không được để trống")
                    continue
                input_commission_rate = int(input_commission_rate)
                if input_commission_rate < 0 or input_commission_rate > 100:
                    print("Tỉ lệ hoa hồng phải từ 0 đến 100!")
                    continue
            except ValueError:
                print("Bạn cần nhập vào một số nguyên hợp lệ!")
                continue
            break

        new_salesperson = Salesperson(input_id, input_name, input_base_salary, input_sales_amount, input_commission_rate)
        self.salespersons.append(new_salesperson)
        print(f"Đã thêm nhân viên bán hàng có mã số {input_id} thành công!")

    def show_all(self):
        if not self.salespersons:
            print("Danh sách nhân viên hiện tại đang trống!")
            return
        
        print("\n" + "—" * 50 + " DANH SÁCH NHÂN VIÊN BÁN HÀNG " + "—" * 50)
        header = f"| {'Mã NV':<10} | {'Họ tên':<25} | {'Lương cứng':<12} | {'Doanh số':<15} | {'Tỷ lệ (%)':<10} | {'Tiền hoa hồng':<15} | {'Tổng thu nhập':<15} | {'Phân loại':<12} |"
        print("-" * len(header))
        print(header)
        print("-" * len(header))
        
        for p in self.salespersons:
            print(f"| {p.id:<10} | {p.name:<25} | {p.base_salary:<12,} | {p.sales_amount:<15,} | {p.commission_rate:<10} | {p.commission_amount:<15,.0f} | {p.total_income:<15,.0f} | {p.income_type:<12} |")
        
        print("-" * len(header) + "\n")

    def update_salesperson(self):
        input_id = input("Nhập vào id nhân viên bán hàng cần sửa: ").strip().upper()
        if not input_id:
            print("Id nhân viên bán hàng không được để trống!")
            return
        
        target_salesperson = None
        for p in self.salespersons:
            if p.id == input_id:
                target_salesperson = p
                break
        
        if not target_salesperson:
            print("Nhân viên bán hàng không tồn tại!")
            return
            
        print(f"--- Đang cập nhật thông tin cho nhân viên: {target_salesperson.name} ---")
        while True:
            try:
                input_base_salary = input("Nhập vào lương cứng mới: ").strip()
                if not input_base_salary:
                    print("Lương cứng không được để trống")
                    continue
                input_base_salary = int(input_base_salary)
                if input_base_salary < 0:
                    print("Lương cứng phải >= 0!")
                    continue
            except ValueError:
                print("Vui lòng nhập số nguyên hợp lệ!")
                continue
            break

        while True:
            try:
                input_sales_amount = input("Nhập vào doanh số bán hàng mới: ").strip()
                if not input_sales_amount:
                    print("Doanh số không được để trống")
                    continue
                input_sales_amount = int(input_sales_amount)
                if input_sales_amount < 0:
                    print("Doanh số phải >= 0!")
                    continue
            except ValueError:
                print("Vui lòng nhập số nguyên hợp lệ!")
                continue
            break

        while True:
            try:
                input_commission_rate = input("Nhập vào tỉ lệ hoa hồng mới (%): ").strip()
                if not input_commission_rate:
                    print("Tỉ lệ hoa hồng không được để trống")
                    continue
                input_commission_rate = int(input_commission_rate)
                if input_commission_rate < 0 or input_commission_rate > 100:
                    print("Tỉ lệ hoa hồng phải từ 0 đến 100!")
                    continue
            except ValueError:
                print("Vui lòng nhập số nguyên hợp lệ!")
                continue
            break

        target_salesperson.base_salary = input_base_salary
        target_salesperson.sales_amount = input_sales_amount
        target_salesperson.commission_rate = input_commission_rate
        target_salesperson.update_calculations()
        
        print(f"Đã cập nhật nhân viên {input_id} thành công!")

    def delete_salesperson(self):
        input_id = input("Nhập vào id nhân viên bán hàng cần xóa: ").strip().upper()
        if not input_id:
            print("Id nhân viên bán hàng không được để trống!")
            return
        
        for p in self.salespersons:
            if p.id == input_id:
                self.salespersons.remove(p)
                print(f"Đã xóa thành công nhân viên {input_id}!")
                return
                
        print("Nhân viên bán hàng không tồn tại!")

    def search_salesperson(self):
        input_name = input("Nhập vào tên nhân viên bán hàng cần tìm: ").strip()
        if not input_name:
            print("Tên nhân viên không được để trống!")
            return
            
        list_found = []
        for p in self.salespersons:
            if input_name.lower() in p.name.lower():
                list_found.append(p)
        
        if not list_found:
            print("Không tìm thấy nhân viên nào!")
            return
            
        print("\n--- KẾT QUẢ TÌM KIẾM ---")
        for p in list_found:
            print(f"| {p.id:<10} | {p.name:<25} | Tổng thu nhập: {p.total_income:,.0f} | Loại: {p.income_type} |")
        print()

def main():
    manager = SalespersonManager()
    while True:
        choice = input("""================ MENU ================
1. Hiển thị danh sách nhân viên bán hàng
2. Thêm nhân viên bán hàng mới
3. Cập nhật nhân viên bán hàng
4. Xóa nhân viên bán hàng
5. Tìm kiếm nhân viên bán hàng
6. Thoát
=====================================
Nhập lựa chọn của bạn: """)
        match choice:
            case "1":
                manager.show_all()
            case "2":
                manager.add_salesperson()
            case "3":
                manager.update_salesperson()
            case "4":
                manager.delete_salesperson()
            case "5":
                manager.search_salesperson()
            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý nhân viên bán hàng!")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng nhập lại")

if __name__ == "__main__":
    main()