from abc import ABC, abstractmethod

class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, employee_code: str, full_name: str):
        if not self.validate_employee_code(employee_code):
            raise ValueError("Mã nhân sự không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng RKE.")
        self.__employee_code = employee_code
        self._full_name = self._normalize_name(full_name)
        self.__working_hours = 0.0

    @property
    def employee_code(self):
        return self.__employee_code

    @property
    def full_name(self):
        return self._full_name

    @full_name.setter
    def full_name(self, value: str):
        self._full_name = self._normalize_name(value)

    @property
    def working_hours(self):
        return self.__working_hours

    def _increment_working_hours(self, hours: float):
        if hours <= 0:
            raise ValueError("Số giờ làm việc cộng thêm không được nhỏ hơn hoặc bằng 0.")
        self.__working_hours += hours

    def _normalize_name(self, name: str) -> str:
        return " ".join(name.strip().upper().split())

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress: float):
        pass

    @staticmethod
    def validate_employee_code(emp_code: str) -> bool:
        return isinstance(emp_code, str) and len(emp_code) == 10 and emp_code.startswith("RKE")

    @classmethod
    def update_base_salary_rate(cls, new_rate: float):
        if new_rate < 0:
            raise ValueError("Mức lương cơ sở không được âm.")
        cls.base_salary_rate = new_rate

    def __add__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours + other.working_hours

    def __lt__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours


class Lecturer(BaseEmployee):
    def __init__(self, employee_code: str, full_name: str):
        super().__init__(employee_code, full_name)
        self.teaching_slots = 0
        self.kpi_progress = 0.0

    def conduct_class(self):
        self.teaching_slots += 1
        self._increment_working_hours(2.0)

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.teaching_slots * 500000)

    def update_kpi(self, progress: float):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0.")
        self.kpi_progress = progress


class AdmissionStaff(BaseEmployee):
    def __init__(self, employee_code: str, full_name: str, kpi_target: float = 100000000.0):
        super().__init__(employee_code, full_name)
        self.revenue_generated = 0.0
        self.kpi_target = kpi_target

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.revenue_generated * 0.05)

    def update_kpi(self, progress: float):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0.")
        self.revenue_generated += progress


class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, employee_code: str, full_name: str, kpi_target: float = 100000000.0):
        Lecturer.__init__(self, employee_code, full_name)
        AdmissionStaff.__init__(self, employee_code, full_name, kpi_target)

    def calculate_salary(self):
        base_and_slots = Lecturer.calculate_salary(self)
        commission = self.revenue_generated * 0.05
        return base_and_slots + commission

    def update_kpi(self, progress: float):
        AdmissionStaff.update_kpi(self, progress)


class VietcombankCorporateService:
    def transfer_salary(self, employee: BaseEmployee, amount: float):
        print("[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,.0f} VND tới nhân sự {employee.employee_code}.")


class TechcombankCorporateService:
    def transfer_salary(self, employee: BaseEmployee, amount: float):
        print("[Hệ thống TCB Business]: Kết nối an toàn đến lõi API Rikkei HR...")
        print("Kiểm tra hợp chuẩn Duck Typing thành công!")
        print(f"Hệ thống tự động Techcombank đã chuyển khoản khoản lương {amount:,.0f} VND cho mã {employee.employee_code}.")


def execute_payroll(payment_service, employee, amount):
    if not hasattr(payment_service, "transfer_salary") or not callable(getattr(payment_service, "transfer_salary")):
        raise AttributeError("Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật.")
    payment_service.transfer_salary(employee, amount)


def main():
    employees = []
    current_employee = None

    while True:
        print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
        print("1. Tuyển dụng nhân sự mới (Chọn loại hợp đồng nhân sự)")
        print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
        print("3. Ghi nhận công nhật & Cập nhật KPI (Tính đa hình)")
        print("4. Tổng hợp quỹ lương và ngân sách chi trả")
        print("5. Kiểm tra gộp giờ làm việc & So sánh hiệu suất (Overloading)")
        print("6. Giải ngân lương qua Cổng thanh toán đối tác (Duck Typing)")
        print("7. Thoát chương trình")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-7): ").strip()

        if choice == "1":
            print("\n--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
            print("1. Lecturer (Giảng viên chuyên trách)")
            print("2. Admission Staff (Nhân viên Tuyển sinh)")
            print("3. Hybrid Manager (Quản lý kiêm Giảng dạy)")
            
            type_choice = input("Chọn loại nhân sự (1-3): ").strip()
            emp_code = input("Nhập mã nhân sự 10 ký tự: ").strip()
            full_name = input("Nhập họ và tên: ").strip()

            try:
                if type_choice == "1":
                    new_emp = Lecturer(emp_code, full_name)
                    print("Tuyển dụng Giảng viên thành công!")
                elif type_choice == "2":
                    new_emp = AdmissionStaff(emp_code, full_name)
                    print("Tuyển dụng Nhân viên Tuyển sinh thành công!")
                elif type_choice == "3":
                    new_emp = HybridManager(emp_code, full_name)
                    print("Tuyển dụng Quản lý Hybrid thành công!")
                else:
                    print("Lựa chọn loại nhân sự không hợp lệ!")
                    continue
                
                employees.append(new_emp)
                current_employee = new_emp
                print(f"Tên nhân sự: {current_employee.full_name}")
            except ValueError as e:
                print(f"Mã nhân sự không hợp lệ! {e}")

        elif choice == "2":
            if not current_employee:
                print("Lỗi: Hiện chưa có nhân sự nào được chọn hoặc khởi tạo trong hệ thống!")
                continue

            print("\n--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
            print(f"Loại nhân sự: {type(current_employee).__name__}")
            print(f"Tổ chức: {current_employee.company_name}")
            print(f"Mã nhân sự: {current_employee.employee_code}")
            print(f"Họ và tên: {current_employee.full_name}")
            print(f"Số giờ làm việc: {current_employee.working_hours:.1f} giờ")
            
            if isinstance(current_employee, Lecturer):
                print(f"Số ca đã dạy: {current_employee.teaching_slots} ca")
            if isinstance(current_employee, AdmissionStaff):
                print(f"Doanh số mang về: {current_employee.revenue_generated:,.0f} VND")
            
            print("\n[MRO Đường đi kế thừa kỹ thuật]:")
            mro_list = [cls.__name__ for cls in type(current_employee).__mro__]
            print(" -> ".join(mro_list))

        elif choice == "3":
            if not current_employee:
                print("Lỗi: Hiện chưa có nhân sự nào hoạt động!")
                continue

            print("\n--- GHI NHẬN CÔNG NHẬT & HIỆU SUẤT ---")
            print("1. Ghi nhận tham gia đứng lớp (Chỉ dành cho Giảng viên/Hybrid)")
            print("2. Cập nhật tiến độ KPI / Doanh số")
            task_choice = input("Chọn tác vụ (1-2): ").strip()

            try:
                if task_choice == "1":
                    if isinstance(current_employee, Lecturer):
                        current_employee.conduct_class()
                        print("Ghi nhận thành công! Thầy/Cô đã hoàn thành thêm 1 ca dạy.")
                        print(f"Số ca dạy hiện tại: {current_employee.teaching_slots} ca.")
                        print(f"Số giờ làm việc tích lũy: {current_employee.working_hours:.1f} giờ.")
                    else:
                        print("Lỗi: Nhân sự này không có chức năng giảng dạy!")
                elif task_choice == "2":
                    if isinstance(current_employee, HybridManager) or isinstance(current_employee, AdmissionStaff):
                        rev = float(input("Nhập giá trị doanh số hợp đồng mới mang về: "))
                        current_employee.update_kpi(rev)
                        print("\nCập nhật KPI thành công!")
                        print(f"Doanh số tích lũy mới: {current_employee.revenue_generated:,.0f} VND.")
                    elif isinstance(current_employee, Lecturer):
                        prog = float(input("Nhập phần trăm tiến độ bài giảng hoàn thành (ví dụ 90): "))
                        current_employee.update_kpi(prog)
                        print("\nCập nhật KPI bài giảng thành công!")
                else:
                    print("Tác vụ không đúng yêu cầu.")
            except ValueError as e:
                print(f"Lỗi hệ thống: {e}")

        elif choice == "4":
            if not current_employee:
                print("Lỗi: Chưa có nhân sự đang hoạt động.")
                continue

            salary = current_employee.calculate_salary()
            print("\n--- CHI TIẾT QUỸ LƯƠNG NHÂN SỰ ---")
            print(f"Nhân sự: {current_employee.full_name} (Loại: {type(current_employee).__name__})")
            print(f"Mức lương cơ sở hệ thống: {current_employee.base_salary_rate:,.0f} VND")
            print(f"Số giờ làm việc tích lũy: {current_employee.working_hours:.1f} giờ")
            print(f"Lương cứng tính theo giờ: {current_employee.working_hours * current_employee.base_salary_rate:,.0f} VND")
            
            extra = salary - (current_employee.working_hours * current_employee.base_salary_rate)
            print(f"Phụ cấp ca dạy + Hoa hồng tuyển sinh tích hợp: {extra:,.0f} VND")
            print(f"Tổng lương thực nhận tháng này: {salary:,.0f} VND")

        elif choice == "5":
            if not current_employee:
                print("Lỗi: Chưa có nhân sự active để so sánh.")
                continue
                
            available_targets = [e for e in employees if e.employee_code != current_employee.employee_code]
            if not available_targets:
                print("Hệ thống chỉ có 1 nhân sự duy nhất. Vui lòng tuyển thêm để đối chiếu!")
                continue

            print("\n--- ĐỒNG BỘ & SO SÁNH GIỜ CÔNG (OPERATOR OVERLOADING) ---")
            print(f"Nhân sự hiện tại (A): {current_employee.full_name} (Giờ công: {current_employee.working_hours:.1f} giờ)")
            print("Danh sách nhân sự đối ứng trong cơ sở dữ liệu:")
            for idx, emp in enumerate(available_targets):
                print(f"[{idx}] Mã: {emp.employee_code} - Tên: {emp.full_name} - Giờ: {emp.working_hours:.1f} giờ")
            
            try:
                target_idx = int(input("Chọn số thứ tự nhân sự đối ứng (B) từ danh sách: "))
                other_employee = available_targets[target_idx]
                
                is_less = current_employee < other_employee
                comp_result = "ÍT HƠN" if is_less else "KHÔNG ÍT HƠN"
                print(f"[Kết quả So sánh (__lt__)]: Giờ công cống hin của nhân sự A {comp_result} nhân sự B.")
                
                total_hours = current_employee + other_employee
                print(f"[Kết quả Tổng hợp (__add__)]: Tổng số giờ làm việc của cả 2 nhân sự là: {total_hours:.1f} giờ.")
            except (ValueError, IndexError):
                print("Chỉ mục lựa chọn không chính xác.")

        elif choice == "6":
            if not current_employee:
                print("Lỗi: Không tìm thấy đối tượng thụ hưởng để thanh toán.")
                continue

            print("\n--- CHI TRẢ LƯƠNG QUA CỔNG ĐỐI TÁC TRUNG GIAN ---")
            print("1. Chi trả qua tài khoản Doanh nghiệp Vietcombank")
            print("2. Chi trả qua tài khoản Doanh nghiệp Techcombank")
            print("3. Thử nghiệm thiết bị lỗi không hỗ trợ API kết nối (Test Edge Case)")
            
            gate_choice = input("Chọn cổng ngân hàng (1-3): ").strip()
            amount_to_pay = current_employee.calculate_salary()

            if gate_choice == "1":
                service = VietcombankCorporateService()
            elif gate_choice == "2":
                service = TechcombankCorporateService()
            elif gate_choice == "3":
                class FaultyDevice: pass
                service = FaultyDevice()
            else:
                print("Lựa chọn sai danh mục liên kết.")
                continue

            try:
                execute_payroll(service, current_employee, amount_to_pay)
            except AttributeError as e:
                print(f"[CRITICAL ERROR bắt bằng Duck Typing]: {e}")

        elif choice == "7":
            print("\nCảm ơn đã sử dụng hệ thống Quản lý Nhân sự Rikkei Education Pro!")
            break
        else:
            print("Mã lệnh Menu sai quy định, vui lòng nhập số từ 1 đến 7.")

if __name__ == "__main__":
    main()