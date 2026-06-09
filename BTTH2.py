atm_vault_balance = 50000000  
user_account_balance = 10000000 

def main():
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")
        
        choice = input("Vui lòng chọn giao dịch (1-4): ")
        
        if choice == '1':
            display_balances()
            
        elif choice == '2':
            print("--- NẠP TIỀN ---")
            try:
                amount = int(input("Nhập số tiền muốn nạp: "))
                if deposit_money(amount):
                    print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,.0f} VND.")
                else:
                    print("Số tiền không hợp lệ.")
            except ValueError:
                print("Lỗi: Vui lòng nhập số nguyên.")
                
        elif choice == '3':
            print("--- RÚT TIỀN ---")
            try:
                amount = int(input("Nhập số tiền cần rút: "))
                status = check_withdrawal_rules(amount)
                
                if status == "OK":
                    fee = 1100
                    total_needed = amount + fee
                    print("Giao dịch đang xử lý...")
                    execute_withdrawal(total_needed, amount)
                    print(f"Phí giao dịch: {fee:,.0f} VND")
                    print(f"Bạn đã rút thành công {amount:,.0f} VND.")
                    print(f"Số dư tài khoản còn lại: {user_account_balance:,.0f} VND.")
                
                elif status == "INVALID_AMOUNT":
                    print("Số tiền không hợp lệ.")
                elif status == "NOT_MULTIPLE":
                    print("Số tiền rút phải là bội số của 50,000.")
                elif status == "INSUFFICIENT_FUNDS":
                    print("Giao dịch thất bại: Số dư tài khoản không đủ (bao gồm phí 1,100 VND).")
                elif status == "ATM_OUT_OF_CASH":
                    print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
                    
            except ValueError:
                print("Lỗi: Vui lòng nhập số nguyên.")
                
        elif choice == '4':
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn từ 1-4.")
            
def display_balances():
    print("--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,.0f} VND")
    print(f"Tiền mặt trong ATM: {atm_vault_balance:,.0f} VND")

def deposit_money(amount):
    global user_account_balance, atm_vault_balance
    
    if amount <= 0:
        return False
    
    user_account_balance += amount
    atm_vault_balance += amount
    return True

def check_withdrawal_rules(amount):
    fee = 1100
    total_deduction = amount + fee
    
    if amount <= 0:
        return "INVALID_AMOUNT"
    
    if amount % 50000 != 0:
        return "NOT_MULTIPLE"
    
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
    
    return "OK"

def execute_withdrawal(total_deduction, amount_to_dispense):
    global user_account_balance, atm_vault_balance
    
    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense



# Chạy chương trình
if __name__ == "__main__":
    main()