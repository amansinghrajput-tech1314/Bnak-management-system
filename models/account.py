class Account:
    def __init__(self, account_number, account_holder, account_type, balance, email, phone, is_admin=False):
        self.account_number = account_number
        self.account_holder = account_holder
        self.account_type = account_type
        self.balance = float(balance)
        self.email = email
        self.phone = phone
        self.is_admin = bool(is_admin)

    def to_dict(self):
        return {
            "Account Number": self.account_number,
            "Holder Name": self.account_holder,
            "Type": self.account_type,
            "Balance": f"${self.balance:,.2f}",
            "Email": self.email,
            "Phone": self.phone,
            "Role": "Admin" if self.is_admin else "Customer"
        }