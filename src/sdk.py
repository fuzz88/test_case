from abc import ABC, abstractmethod

# API для взаимодействия с аппаратурой банкомата.
# Краткий ликбез по устройству банкомата:
# - деньги расположены в кассетах, кассеты устанавливаются инкассацией;
# - в каждой кассете лежат свои купюры, количество известно инкассатору при установке
# - банкомат может подсчитать оставшиеся в кассетах банкноты, но эта операция занимает около 10 секунд, и шумная, её стоит вызывать как можно реже.
# - интерфейс SDK может быть изменён/расширен по договорённости сторон, если это необходимо


class SDK(ABC):
    @abstractmethod
    def count_banknotes(self, banknote: int) -> int:
        pass

    @abstractmethod
    def move_banknote_to_dispenser(self, banknote: int, count: int) -> None:
        pass

    @abstractmethod
    def open_dispenser(self) -> None:
        pass


class BankomatSDK(SDK):
    def __init__(self):
        self.dispenser = []
        self.balance = []

    def count_banknotes(self, banknote):
        # takes numbers from balance
        return 1
    
    def move_banknote_to_dispenser(self, banknote, count):
        # decrements balance
        self.dispenser.append((banknote, count))

    def open_dispenser(self):
        # banknotes ready and can be taken
        print(self.dispenser)
        self.dispenser = []
