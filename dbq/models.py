import math
from datetime import date

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

from dbq.database import SessionFactory


class Base(DeclarativeBase): pass

class Supplier(Base):
    __tablename__ = "suppliers"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    type: Mapped[str]
    inn: Mapped[str] = mapped_column(String(10))
    rate: Mapped[int]
    date_start_work: Mapped[date]

class MaterialType(Base):
    __tablename__ = "material_types"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    def_percentage: Mapped[float]

class ProductType(Base):
    __tablename__ = "product_types"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    ratio: Mapped[float]

class Material(Base):
    __tablename__ = "materials"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    type_id: Mapped[int] = mapped_column(ForeignKey("material_types.id", ondelete="CASCADE"))
    type: Mapped["MaterialType"] = relationship(lazy="selectin")
    unit_cost: Mapped[float]
    count: Mapped[int]
    min_count: Mapped[int]
    count_pack: Mapped[int]
    unit: Mapped[str]
    orders: Mapped[list["Order"]] = relationship(lazy="selectin")

    @staticmethod
    def part_cost(count: int, min_count: int, count_pack: int, unit_cost) -> float:
        if count >= min_count:
            return round(min_count * unit_cost, 2)

        deficit = min_count - count
        packs_needed = math.floor(deficit / count_pack)
        return round(packs_needed * count_pack * unit_cost, 2)

    @property
    def get_part_cost(self):
        return self.part_cost(self.count, self.min_count, self.count_pack, self.unit_cost)

    @property
    def suppliers(self):
        return {order.supplier for order in self.orders}

    def save(self):
        with SessionFactory() as session:
            session.add(self)
            session.commit()

    @staticmethod
    def get_all():
        with SessionFactory() as session:
            return session.query(Material).order_by(Material.id.desc()).all()


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True)
    material_id: Mapped[int] = mapped_column(ForeignKey("materials.id", ondelete="CASCADE"))
    material: Mapped["Material"] = relationship(lazy="selectin")
    supplier_id: Mapped[int] = mapped_column(ForeignKey("suppliers.id", ondelete="CASCADE"))
    supplier: Mapped["Supplier"] = relationship(lazy="selectin")

