class Transaction:
    def __init__(self, tx_id, account_number, tx_type, amount, balance_after, timestamp):
        self.tx_id = tx_id
        self.account_number = account_number
        self.tx_type = tx_type
        self.amount = float(amount)
        self.balance_after = float(balance_after)
        self.timestamp = timestamp

    def to_row(self):
        return f"[{self.timestamp}] ID: {self.tx_id} | {self.tx_type:<10} | Amount: ${self.amount:,.2f} | Balance: ${self.balance_after:,.2f}"