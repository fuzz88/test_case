from atm import ATM
from sdk import BankomatSDK

if __name__ == "__main__":
    sdk = BankomatSDK()
    atm = ATM([1, 2, 5, 7, 7, 10], sdk=sdk)
    atm.exchange_banknotes(15)
