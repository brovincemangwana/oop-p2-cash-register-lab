# Cash Register

A Python `CashRegister` class that simulates checkout for an e-commerce site.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pytest
pytest
```

## Usage

Run from the `lib` directory:

```python
from cash_register import CashRegister

register = CashRegister(20)          # optional discount, integer 0-100
register.add_item("book", 5.00, 3)   # total: 15.0
register.add_item("pen", 1.00)       # total: 16.0
register.void_last_transaction()     # total: 15.0
register.apply_discount()            # After the discount, the total comes to $12.
```

## Behaviour notes

- An invalid discount prints `Not valid discount` and leaves it unchanged.
- `apply_discount()` removes the latest transaction record, so that purchase can no longer be voided. Its items and discounted cost stay in the sale.

## Tests passing

![All 14 tests passing](screenshot.png)
