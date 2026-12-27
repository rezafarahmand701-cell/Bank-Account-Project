class BankAccount:
   
    def init(self, owner, balance):
        self.owner = owner
        self.is_active = True
        self._balance = 0
        self.balance = balance
        self._history = []  
    
    @property
    def balance(self):
        return self._balance
    
    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("حساب مسدود است")

        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")

        self._balance = value
        
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ واریزی باید مثبت باشد")

        self.balance = self.balance + amount

        self._history.append(f"Deposit: {amount}")
        
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")

        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")

        self.balance = self.balance - amount

        self._history.append(f"Withdraw: {amount}")
        
    @property
    def history(self):
        return self._history.copy()     
        
    def len(self):
        return len(self._history)    
    
    def getitem(self, index):
        return self._history[index] 
    
    def str(self):
        return f"حساب {self.owner} | موجودی: {self.balance} تومان"
    
    def repr(self):
        return f"BankAccount('{self.owner}', {self.balance})"
    
    def eq(self, other):
        return self.balance == other.balance
    
    def lt(self, other):
        return self.balance < other.balance    
        
    def add(self, other):
        new_owner = self.owner + " & " + other.owner
        new_balance = self.balance + other.balance
        return BankAccount(new_owner, new_balance)   
    def iadd(self, amount):
        self.deposit(amount)
        return self    
    def close_account(self):
        self.is_active = False  
        
    def bool(self):
        if not self.is_active:
            return False

        if self.balance == 0:
            return False

        return True
        
    def float(self):
        return float(self.balance)
    
    
    

def main():

   
    account = BankAccount("Ali", 5000)
    print(account)

  
    account.deposit(2000)
    account.withdraw(1000)

    print("تاریخچه تراکنش‌ها:", account.history)
    print("تعداد تراکنش‌ها:", len(account))

   
    try:
        account.balance = -500
    except ValueError as error:
        print(error)

   
    acc2 = BankAccount("Reza", 3000)

  
    print("برابری دو حساب:", account == acc2)
    print("بزرگتر بودن حساب اول:", account > acc2)

    acc3 = account + acc2
    print(acc3)

   
    account.close_account()

    try:
        account.deposit(500)
    except ValueError as error:
        print(error)

   
    print("موجودی حساب:", float(account))

    if account:
        print("حساب فعال است و موجودی دارد.")
    else:
        print("حساب غیرفعال است یا موجودی ندارد.")


if name == "main":
    main()