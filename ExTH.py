class Employee:
    def __init__(self, employee_id, name):
        self.id = employee_id
        self.name = name

class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, base_salary, bonus):
        super().__init__(employee_id, name)
        self.base_salary = base_salary
        self.bonus = bonus

    def salary(self):
        return self.base_salary + self.bonus
    
    def display_info(self):
        print(f"Mã NV: {self.id} | Họ tên: {self.name} | Loại: Full-time")

    def calculate_salary(self):
        print(f"Mã NV: {self.id} | Họ tên: {self.name} | Lương: {self.salary():,.0f} VNĐ")

class PartTimeEmployee(Employee):
    def __init__(self, employee_id, name, working_hours, hourly_rate):
        super().__init__(employee_id, name)
        self.woking_hours = working_hours
        self.hourly_rate = hourly_rate

    def salary(self):
        return self.woking_hours + self.hourly_rate
    
    def display_info(self):
        print(f"Mã NV: {self.id} | Họ tên: {self.name} | Loại: Part-time")

    def calculate_salary(self):
        print(f"Mã NV: {self.id} | Họ tên: {self.name} | Lương: {self.salary():,.0f} VNĐ")
    

class InternEmployee(Employee):
    def __init__(self, employee_id, name, allowance):
        super().__init__(employee_id, name)
        self.allowance = allowance

    def salary(self):
        return self.allowance
    
    def display_info(self):
        print(f"Mã NV: {self.id} | Họ tên: {self.name} | Loại: Intern")

    def calculate_salary(self):
        print(f"Mã NV: {self.id} | Họ tên: {self.name} | Lương: {self.salary():,.0f} VNĐ")

employees = [
    FullTimeEmployee("E001", "Nguyen Van A", 15000000, 3000000),
    PartTimeEmployee("E002", "Tran Thi B", 80, 50000),
    InternEmployee("E003", "Le Van C", 3000000)
]

# class Robot:
#     def run():
#         print("Robot is running")
# obj = Robot()
# obj.run()
def display_employee(data):
    print('--- DANH SÁCH NHÂN VIÊN ---')
    for idx in data:
        if len(data) == 0:
            print("Danh sách hiện tại đang trống! ")
        else:
            idx.display_info()

def display_salary(data):
    print('--- DANH SÁCH NHÂN VIÊN ---')
    for idx in data:
        if len(data) == 0:
            print("Danh sách hiện tại đang trống! ")
        else:
            idx.calculate_salary()

def main():
    while True:
        try: 
            choice = int(input('''
=== EMPLOYEE SALARY MANAGER ===
1. Xem danh sách nhân viên
2. Tính lương toàn bộ nhân viên
3. Thoát chương trình
================================
Chọn chức năng (1-3):
'''))
            if choice < 1 or choice > 3:
                print("Chức năng không tồn tại")

            match choice:
                case 1:
                    display_employee(employees)
                case 2: 
                    display_salary(employees)
                case 3:
                    print('Cảm ơn bạn đã sử dụng Employee Salary Manager!')
                    break
        except ValueError:
            print("Dữ liệu không hợp lệ! ")
main()
