from hairflow.core.models import Order
from hairflow.modules.scheduling.domain.order_domain import OrderDomain 


class OrderFactory:
    def model_to_entity(self, model: Order) -> OrderDomain:
        return OrderDomain(
            id=model.id,
            schedule_id=model.schedule_id,
            total_price=model.total_price,
            status=model.status
        )
