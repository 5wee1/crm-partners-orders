import re

class Validator:

    @staticmethod
    def __validate_empty(text: str) -> bool:
        return len(text) > 0

    @staticmethod
    def __validate_int(num: str) -> bool:
        try:
            int(num)  # Примет и "5", и "3.14"
            return True
        except Exception:
            return False

    @staticmethod
    def __validate_float(num: str) -> bool:
        return float(num) > 0

    @staticmethod
    def __validate_num(num: str) -> bool:
        num = float(num)
        if num > 0:
            return True


    @staticmethod
    def validate(name: str, count: str, unit: str, count_pack: str, min_count: str, unit_cost: str) -> str | None:
        if (not Validator.__validate_empty(name) or
                not Validator.__validate_empty(count) or
                not Validator.__validate_empty(unit) or
                not Validator.__validate_empty(count_pack) or
                not Validator.__validate_empty(min_count) or
                not Validator.__validate_empty(unit_cost)):
            return "Заполните все поля"
        if not Validator.__validate_int(count):
            return "Количество на складе должно быть целым числом"
        if not Validator.__validate_int(count_pack):
            return "Количество в упаковке должно быть целым числом"
        if not Validator.__validate_int(min_count):
            return "Минимальное количество должно быть целым числом"
        if not Validator.__validate_float(unit_cost):
            return "Цена должна быть числом"
        if (not Validator.__validate_num(count) or
                not Validator.__validate_num(count_pack) or
                not Validator.__validate_num(min_count) or
                not Validator.__validate_num(unit_cost)):
            return "Числа должны быть больше 0"





