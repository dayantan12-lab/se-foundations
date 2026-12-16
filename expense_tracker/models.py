from dataclasses import dataclass
import datetime

@dataclass
class Expense:
    title: str
    cost_cents: int
    category: str
    date: datetime.date
    id: int
        