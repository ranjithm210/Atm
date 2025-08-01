from Bank import Account
from datetime import datetime

a1 = Account('Sagar', 143, 10000)

while True:
    print('Welcome to SBI ')

    print(

        """

        1. Deposit
        2. Withdrawal
        3. Mini Statement
        
        """
    )

    option = int(input('Select any one of the options above : '))

    if option == 1:
        # print(globals())
        amount = int(input("Enter the Amount :"))
        a1.deposit(amount)
        a1.transactions.append(amount)
        print('Available Balance : ', a1.balance)
    if option ==2:
        amount = int(input("Enter the Amount :"))
        a1.withdrawal(amount)
        a1.transactions.append(-amount)
        print('Available Balance : ', a1.balance)
    if option == 3:
        dt = datetime.now()
        date = dt.strftime("%d-%m-%Y")
        time = dt.strftime("%I : %M %p")
        print(
            f"""
                                State Bank of India
            Date: {date}                                    Time: {time}

            Last Transactions:
            """
        )
        for transaction in a1.transactions:
            print(transaction)
        print("Available Balance: ", a1.balance)



