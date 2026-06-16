""" 
    PHÂN TÍCH 
    TRONG CLASS BankAccount TA SẼ CÓ
    CÁC THUỘC TÍNH LIÊN QUAN ATTRIBUTES
    + BANK_NAME = Vietcombank
    + __transaction_fee -> PRIVATE
    + KHỞI TẠO
    - account_number : số tài khoản
    - __account_name : Tên chủ thẻ -> PRIVATE ĐỂ CÓ THỂ LẤY BẰNG SETTER VÀ:
    Loại bỏ khoảng trắng thừa.
    Chuyển toàn bộ thành chữ IN HOA.
    - __balance ->PRIVATE VÀ ĐẶT NÓ MẶC ĐỊNH = 0
    Class Method & Static Method:
    Static Method 
    validate_account_number(account_number)
    -> Kiểm tra số tài khoản đầu vào. Phải là chuỗi chứa toàn số (digits) và có đúng 10 ký tự. 
    Trả về True/False.
    Class Method 
    update_transaction_fee(cls, new_fee): 
    -> Cho phép hệ thống thay đổi phí giao dịch chung cho toàn bộ các 
    tài khoản.
    Instance Methods :
    
    deposit(amount): Nạp tiền. Cộng tiền vào __balance.
    
    withdraw(amount): Rút tiền. Số tiền bị trừ = amount + transaction_fee. 
    Phải kiểm tra xem số dư có đủ để rút và trả phí không.
    
    display_info(): In ra màn hình thông tin: Tên ngân hàng (lấy từ class attribute),
    Số TK, Tên chủ TK, và Số dư hiện tại.
        
    
"""

class BankAccount:
    bank_name = "Vietcombank"
    __transaction_fee = 2000
    def __init__(self, name_account, account_number):
        self.number_account = account_number
        self.name = name_account
        self.__balance = 0
        
    @property
    def name(self):
        return  self.__name
    @name.setter
    def name(self, value):
        self.__name = value.strip().upper()
    
    
    @property
    def balance(self):
        return self.__balance
    
    @classmethod
    def get_transaction_fee(cls):
        return cls.__transaction_fee
    @classmethod
    def update_transaction_fee(cls, value):
        cls.__transaction_fee = value
    @staticmethod
    def validate_account_number(number_str) -> bool:
        if len(number_str) != 10 or not number_str.isdigit():
            return False
        return True 
    
    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if amount > self.__balance:
            raise ValueError(f"Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch\nSố dư mới: {self.__balance:,} VND")
        else:
            self.__balance -= (amount + BankAccount.__transaction_fee)
# numnber_account_duplicate = lambda Account_list, number_account: any(ac.number_account == number_account for ac in Account_list)

def open_new_account(Account_list):
    if len(Account_list) == 1:
        print("Bạn đã có tài khoản mỗi người chỉ có 1 tài khoản !.")
        return
    print("---- MỞ  TÀI KHOẢN MỚI ----")
    while True:
        new_number_account = input("Nhập số tài khoản 10 chữ số: ").strip()
        if not new_number_account:
            print("Số tài khoản không được để trống !")
            continue 
        if not BankAccount.validate_account_number(new_number_account):
            print("Số tài khoản không hợp lệ!\nSố tài khoản phải gồm đúng 10 chữ số.")

            continue
        # if numnber_account_duplicate(Account_list, new_number_account):
        #     print("Số tài khoản này đã được sử dụng !")
        #     continue 
        break 
    while True:
        new_account_name = input("Nhập tên chủ tài khoản: ").strip()
        if not new_account_name:
            print("Tên chủ tài khoản không được để trống !")
            continue 
        break
    Account_list.append(BankAccount(name_account=new_account_name, account_number=new_number_account))
    print("Mỏ tài khoản thành công !")
    print(f"Số tài khoản : {new_number_account}")
    print(f"Tên chủ tài khoản: {Account_list[len(Account_list) - 1].name}")

def update_name_account(Account_list):
    if len(Account_list) == 0:
        print("Hệ thống chưa có thông tin tài khoản\nVui lòng mở tài khoản ở Chức năng 1 trước.")
        return
    while True:
        new_name = input("Nhập tên mới: ").strip()
        if not new_name:
            print("Tên tài khoản không được để trống")
            continue 
        break 
    Account_list[0].name = new_name
    print(f"Cập nhật thành công. Tên mới: {Account_list[0].name}")
def recharge(Account_list):
    if len(Account_list) == 0:
        print("Hệ thống chưa có thông tin tài khoản\nVui lòng mở tài khoản ở Chức năng 1 trước.")
        return
    account = Account_list[0]
    try: 
        choose = int(input("""---- GIAO DICH NẠP / RÚT TIỀN ----
1. Nạp tiền
2. Rút tiền
Chọn loại giao dịch (1 - 2): """))
    except ValueError:
        print("Lựa chọn không phủ hợp !")
        return 
    while True:
        try:
            money_to_tranfer = int(input("Nhập số tiền cần giao dịch: "))
        except ValueError:
            print("Số tiền không phù hợp !")
            continue
        if money_to_tranfer < 0:
            print("Số tiền không được âm !")
            continue 
        break 
    match choose:
        case 1:
            print() 
            account.deposit(money_to_tranfer)
            print(f"Nạp tiền thành công: {money_to_tranfer:,} VND")
            print(f"Số dư mới: {account.balance:,} VND")
            print()
        case 2:
            print() 
            try:
                account.withdraw(money_to_tranfer)
            except ValueError as error:
                print(error)
            else:
                print(f"Rút tiền thành công: -{money_to_tranfer:,} VND")
                print(f"Phí giao dịch: {BankAccount.get_transaction_fee():,} VND")
                print(f"Số dư mới: {account.balance:,} VND")
            print() 
        case _:
            print("Chỉ được lựa chọn [1 - 2]") 

def update_new_transaction_fee():
    print("--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
    print(f"Phí giao dịch hiện tại: {BankAccount.get_transaction_fee():,} VND")
    while True:
        try:
            new_transaction = int(input("Nhập phí giao dịch mới: "))
        except ValueError:
            print("Giá trị không phù hợp !")
            continue 
        else:
            if new_transaction < 0:
                print(f"Phí giao dịch không được âm\nPhí giao dịch hiện tại vẫn là {BankAccount.get_transaction_fee():,} VND")
                continue 
            break 
    
    BankAccount.update_transaction_fee(value=new_transaction)
    print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {BankAccount.get_transaction_fee():,} VND")

def show_account(Account_list):
    if len(Account_list) == 0:
        print("Hệ thống chưa có thông tin tài khoản\nVui lòng mở tài khoản ở Chức năng 1 trước.")
        return
    account = Account_list[0]
    print("---- THÔNG TIN TÀI KHOẢN ----")
    print(f"Ngân hàng {BankAccount.bank_name}")   
    print(f"Số tài khoản: {account.number_account}")
    print(f"Tên chủ tài khoản: {account.name}")
    print(f"Số dư hiện tại: {account.balance}")
    print(f"Phí giao dịch: {BankAccount.get_transaction_fee():,} VND")
    
def show_menu() -> str:
    return """===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================
Chọn chức năng (1-6): """

def main():
    account_db = []
    while True:
        try:
            choose = int(input(show_menu()))
        except ValueError:
            print("Lựa chọn không phù hợp !")
            continue 
        match choose:
            case 1:
                print()
                open_new_account(account_db)
                print()
            case 2:
                print()
                show_account(account_db)
                print()
            case 3:
                print()
                recharge(account_db)
                print()
            case 4:
                print()
                update_name_account(account_db)
                print()
            case 5:
                print()
                update_new_transaction_fee()
                print()
            case 6:
                print()
                print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
                print()
                break 
            case _:
                print("Lựa chọn chỉ từ [1 -> 6]")

if __name__ == "__main__":
    main()