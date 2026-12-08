"""Read a filtered tracker diff from stdin and print a Telegram summary."""

import json
import sys
from datetime import date
from decimal import Decimal, DecimalException


PRICE_LABELS = {"regular_price": "обычная цена", "sale_price": "цена со скидкой"}
DISCOUNT_LABELS = {
    "discount_started": "появилась скидка",
    "discount_ended": "скидка закончилась",
}


def format_number(value, signed=False):
    if not isinstance(value, Decimal) or not value.is_finite():
        raise ValueError("prices and percentages must be finite JSON numbers")
    spec = "+,.2f" if signed else ",.2f"
    return format(value, spec).translate(str.maketrans(",.-", " ,−"))


def format_summary(diff):
    lines = [f"Трекер цен · {date.fromisoformat(diff['date']):%d.%m.%Y}"]
    for product in diff["products"]:
        name = " ".join(product["name"].split())
        if not name or not product["changes"]:
            raise ValueError("each product needs a name and at least one change")
        changes = []
        for event in product["changes"]:
            kind = event["kind"]
            if kind in DISCOUNT_LABELS:
                price = format_number(event["price"])
                changes.append(f"{DISCOUNT_LABELS[kind]} ({price} ₽)")
            else:
                label = PRICE_LABELS[kind]
                old = format_number(event["old"])
                new = format_number(event["new"])
                percent = format_number(event["percent"], signed=True)
                changes.append(f"{label}: {old} → {new} ₽ ({percent}%)")
        lines.append(f"{name} · " + ", ".join(changes))

    if len(lines) == 1:
        return ""
    summary = "\n".join(lines)
    if len(summary) > 4096:
        raise ValueError("summary exceeds 4096 characters")
    return summary


def main():
    try:
        diff = json.load(sys.stdin, parse_float=Decimal, parse_int=Decimal)
        summary = format_summary(diff)
    except (AttributeError, DecimalException, KeyError, TypeError, ValueError) as error:
        print(f"Invalid tracker diff: {error}", file=sys.stderr)
        return 1
    if summary:
        print(summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
