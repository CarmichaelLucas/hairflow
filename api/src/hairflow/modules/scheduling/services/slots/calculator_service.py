from typing import List
from hairflow import logger, settings
from datetime import date, datetime, time, timedelta

SLOT_MINUTES = 30

class Calculator:
    def __init__(self) -> None:
        self.available_slots = []
        self.slot = timedelta(minutes=SLOT_MINUTES)

    def __call__(
        self,
        schedule_date: date,
        start_work_time: time,
        end_work_time: time,
        busy_intervals: list[tuple[datetime, datetime]],
        process_time_in_seconds: int
    ) -> List[str]:
        try:
            current_slot = datetime.combine(schedule_date, start_work_time)
            end_of_day = datetime.combine(schedule_date, end_work_time)
            duration = timedelta(seconds=process_time_in_seconds)

            self.__verify_available_slots(
                current_slot=current_slot,
                end_of_day=end_of_day,
                duration=duration,
                busy_intervals=busy_intervals
            )

            return self.available_slots
        except Exception as e:
            logger.error(f'Slots::CalculatorError: {str(e)}')

    def __verify_available_slots(
        self,
        current_slot: datetime,
        end_of_day: datetime,
        duration: timedelta,
        busy_intervals: list[tuple[datetime, datetime]]
    ) -> None:
        while current_slot + duration <= end_of_day:
            slot_end = current_slot + duration

            has_conflict = any(
                current_slot < busy_end and slot_end > busy_start
                for busy_start, busy_end in busy_intervals
            )

            if not has_conflict:
                self.available_slots.append(current_slot.strftime("%H:%M"))

            current_slot += self.slot
