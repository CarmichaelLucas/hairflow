from datetime import datetime, date, time

from enum import Enum
from decimal import Decimal

from sqlalchemy import ForeignKey, Index, UniqueConstraint, Numeric
from sqlalchemy import func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, registry, relationship


table_registry = registry()



@table_registry.mapped_as_dataclass()
class User:
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(init=False, primary_key=True, autoincrement=True)
    name: Mapped[str]
    username: Mapped[str] = mapped_column(unique=True)
    password: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)
    phone: Mapped[str]
    roles: Mapped[JSONB] = mapped_column(JSONB, init=False, nullable=True)
    created_at: Mapped[datetime] = mapped_column(init=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        init=False, server_default=func.now(), onupdate=func.now()
    )

    schedules: Mapped[list["Schedule"]] = relationship(back_populates="user", init=False)


@table_registry.mapped_as_dataclass()
class Product:
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(init=False, primary_key=True, autoincrement=True)
    description: Mapped[str]
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    process_time: Mapped[int]
    created_at: Mapped[datetime] = mapped_column(init=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        init=False, server_default=func.now(), onupdate=func.now()
    )


class HairdresserStatusses(str, Enum):
    active = 'active'
    inactive = 'inactive'


@table_registry.mapped_as_dataclass()
class Hairdresser:
    __tablename__ = "hairdressers"

    id: Mapped[int] = mapped_column(init=False, primary_key=True, autoincrement=True)
    name: Mapped[str]
    status: Mapped[HairdresserStatusses]
    start_time_work_at: Mapped[time]
    end_time_work_at: Mapped[time]
    start_time_rest_at: Mapped[time]
    end_time_rest_at: Mapped[time]
    created_at: Mapped[datetime] = mapped_column(init=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        init=False, server_default=func.now(), onupdate=func.now()
    )

    schedules: Mapped[list["Schedule"]] = relationship(
        back_populates="hairdresser", init=False
    )


class ScheduleStatusses(str, Enum):
    pending = 'pending'
    waiting_approve = 'waiting_approve'
    in_progress = 'in_progress'
    done = 'done'
    cancelled = 'cancelled'


@table_registry.mapped_as_dataclass()
class Schedule:
    __tablename__ = "schedules"
    __table_args__ = (
        Index("idx_schedules_hairdresser_date", "hairdresser_id", "schedule_date"),
        Index("idx_schedules_user_date", "user_id", "schedule_date"),
        Index("idx_schedules_status_expire_at", "status", "expire_at"),
    )

    id: Mapped[int] = mapped_column(init=False, primary_key=True, autoincrement=True)
    hairdresser_id: Mapped[int] = mapped_column(
        ForeignKey("hairdressers.id"),
        nullable=False,
    )
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
    )
    schedule_date: Mapped[date]
    status: Mapped[ScheduleStatusses]
    expire_at: Mapped[datetime] = mapped_column(nullable=True)
    start_schedule_at: Mapped[datetime]
    end_schedule_at: Mapped[datetime]
    created_at: Mapped[datetime] = mapped_column(init=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        init=False, server_default=func.now(), onupdate=func.now()
    )

    hairdresser: Mapped["Hairdresser"] = relationship(back_populates="schedules", init=False)
    user: Mapped["User"] = relationship(back_populates="schedules", init=False)
    orders: Mapped[list["Order"]] = relationship(back_populates="schedule", init=False)


class OrderStatusses(str, Enum):
    pending = 'pending'
    in_progress = 'in_progress'
    done = 'done'
    cancelled = 'cancelled'


@table_registry.mapped_as_dataclass()
class Order:
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(init=False, primary_key=True, autoincrement=True)
    schedule_id: Mapped[int] = mapped_column(
        ForeignKey("schedules.id"),
        nullable=False,
    )
    total_price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    status: Mapped[OrderStatusses]
    created_at: Mapped[datetime] = mapped_column(init=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        init=False, server_default=func.now(), onupdate=func.now()
    )

    schedule: Mapped["Schedule"] = relationship(back_populates="orders", init=False)
    order_products: Mapped[list["OrderProduct"]] = relationship(
        back_populates="order",
        cascade="all, delete-orphan",
        default_factory=list,
    )



@table_registry.mapped_as_dataclass()
class OrderProduct:
    __tablename__ = "order_products"
    __table_args__ = (UniqueConstraint("order_id", "product_id"),)

    id: Mapped[int] = mapped_column(init=False, primary_key=True, autoincrement=True)
    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id"),
        nullable=False,
    )
    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.id"),
        nullable=False,
    )

    order: Mapped["Order"] = relationship(back_populates="order_products", init=False)
    product: Mapped["Product"] = relationship(init=False)
