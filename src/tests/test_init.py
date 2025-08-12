from atm import ATM
from sdk import BankomatSDK, SDK


def test_init_atm():
    sdk = BankomatSDK()
    # TODO:
    # here we want not to take list of banknotes as parameter,
    # but calculate it inside of ATM.__init__ using sdk.count_banknotes,
    # and then keep count of them inside of ATM.
    atm = ATM(banknotes=[1, 2, 5, 7, 7, 10], sdk=sdk)

    assert(isinstance(atm, ATM))
    assert(isinstance(sdk, SDK))
