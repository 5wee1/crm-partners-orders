from dbq.database import session
from dbq.models import *

from openpyxl import load_workbook

def fill_db():
    try:
        # Заполнение типов продукции
        wb = load_workbook("C:/Users/nikit/IdeaProjects/untitled/resources/excel/Product_type_import.xlsx")
        sheet = wb.active

        for row in sheet.iter_rows(min_row=2, values_only=True):
            name, ratio = row  # Изменил coef на ratio согласно модели

            if not name or not ratio:
                continue

            session.add(ProductType(
                name=name,
                ratio=ratio  # Используем ratio вместо coef
            ))
            session.commit()

        print("Типы продукции - OK")

        # Заполнение типов материалов
        wb = load_workbook("C:/Users/nikit/IdeaProjects/untitled/resources/excel/Material_type_import.xlsx")
        sheet = wb.active

        for row in sheet.iter_rows(min_row=2, values_only=True):
            name, def_percentage = row  # Изменил coef на def_percentage

            if not name or not def_percentage:
                continue

            session.add(MaterialType(
                name=name,
                def_percentage=def_percentage  # Используем def_percentage
            ))
            session.commit()

        print("Типы материалов - OK")

        # Заполнение материалов
        wb = load_workbook("C:/Users/nikit/IdeaProjects/untitled/resources/excel/Materials_import.xlsx")  # Предполагаем, что есть файл materials_file
        sheet = wb.active

        for row in sheet.iter_rows(min_row=2, values_only=True):
            name, material_type_name, unit_cost, count, min_count, count_pack, unit = row

            if not material_type_name or not name or not unit_cost or not count or not min_count or not count_pack or not unit:
                continue

            material_type = session.query(MaterialType).filter_by(name=material_type_name).first()

            session.add(Material(
                name=name,
                type_id=material_type.id,
                unit_cost=unit_cost,
                count=count,
                min_count=min_count,
                count_pack=count_pack,
                unit=unit
            ))
            session.commit()

        print("Материалы - OK")

        # Заполнение поставщиков
        wb = load_workbook("C:/Users/nikit/IdeaProjects/untitled/resources/excel/Suppliers_import.xlsx")  # Предполагаем, что есть файл suppliers_file
        sheet = wb.active

        for row in sheet.iter_rows(min_row=2, values_only=True):
            name, type, inn, rate, date_start_work = row  # Упрощенный вариант по сравнению с партнерами

            if not type or not name or not inn or not rate or not date_start_work:
                continue

            session.add(Supplier(
                type=type,
                name=name,
                inn=inn,
                rate=rate,
                date_start_work=date_start_work
            ))
            session.commit()

        print("Поставщики - OK")

        # Заполнение заказов
        wb = load_workbook("C:/Users/nikit/IdeaProjects/untitled/resources/excel/Orders_import.xlsx")
        sheet = wb.active

        for row in sheet.iter_rows(min_row=2, values_only=True):
            material_name, supplier_name = row  # Упрощенный вариант заказа

            if not material_name or not supplier_name:
                continue

            material = session.query(Material).filter_by(name=material_name).first()
            supplier = session.query(Supplier).filter_by(name=supplier_name).first()

            session.add(Order(
                material_id=material.id,
                supplier_id=supplier.id
            ))
            session.commit()

        print("Заказы - OK")

    except Exception as e:
        session.rollback()
        print(f"Ошибка при импорте: {e}")
    finally:
        session.close()
        print("Импорт завершён")