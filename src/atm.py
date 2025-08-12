from sdk import SDK
from copy import copy

# Банкомат.
# Инициализируется набором купюр и умеет выдавать купюры для заданной суммы, либо отвечать отказом.
# При выдаче купюры списываются с баланса банкомата.
# Допустимые номиналы: 50₽, 100₽, 500₽, 1000₽, 5000₽.

class ATM:
    def __init__(self, banknotes: list, sdk: SDK):
        self.banknotes = banknotes
        # TBD: fetch (via SDK) numbers of banknotes for every nominal
        self.sdk = sdk

    def exchange_banknotes(self, amount: int):
        solutions = []

        def traverse(solution, avail):
            if sum(solution) == amount:
                solutions.append(solution)
                return
            
            for idx, banknote in enumerate(avail):
                next_banknotes = copy(avail)
                del next_banknotes[idx]
                traverse(solution + [banknote], next_banknotes)

        banknotes = copy(self.banknotes)

        traverse([], banknotes)

        if len(solutions) > 0:

            for coin in solutions[0]:
                self.sdk.move_banknote_to_dispenser(coin, 1)

            self.sdk.open_dispenser()
        else:
            raise
