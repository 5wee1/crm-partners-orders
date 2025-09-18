import math

from dbq.database import SessionFactory
from dbq.models import ProductType, MaterialType, Material


def get_count_prod(product_type_id, material_id, quantity):
    if product_type_id <= 0:
        return -1
    elif material_id <= 0:
        return -1
    elif quantity <= 0:
        return -1
    with SessionFactory() as session:
        product_type: ProductType = session.query(ProductType).filter(ProductType.id == product_type_id).first()
        if product_type is None:
            return -1
        material: MaterialType = session.query(MaterialType).filter(MaterialType.id == material_id).first()
        if material is None:
            return -1
    count_prod = math.ceil(quantity * product_type.ratio * (1 + material.def_percentage / 100))
    return f"Кол-во продукции: {count_prod}"

print(get_count_prod(1,1,100))
