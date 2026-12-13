# Invoice line parser
import re

# TEXT = """\
# INV-2024-0012 issued 03/11/2024 total EUR 1,250.00
# inv-2024-0013 issued 2024-11-05 total EUR 980.5
# Ref INV-2024-0014x is not valid
# INV-2024-0015 issued 15/11/2024 total EUR 12.00
# """

def parse_invoices(text: str) -> list[dict]:
    invoices = text.split("\n")
    date_pattern = re.compile(r'\w*(\d{2})[/-](\d{2})[/-](\d{4})|(\d{4})-(\d{2})-(\d{2})\w*')
    invoice_pattern = re.compile(r"(inv-\d{4}-\d{4})\b", re.I)
    amount_pattern = re.compile(r"[\d,]+\.\d*")
    invoices_list = []
    for invoice in invoices:
        a = amount_pattern.search(invoice)
        search_date = date_pattern.search(invoice)
        i = invoice_pattern.search(invoice)
        if a is None or search_date is None or i is None:
            continue
        amount = a.group()
        amount = float(amount.replace(',', ''))
        invoice_num = i.group(1).upper()

        if search_date.groups()[2]:
            extracted_date = "-".join(search_date.groups()[:3][::-1])
        else:
            extracted_date = "-".join(search_date.groups()[3:])

        info = {
            'invoice': invoice_num,
            'date': extracted_date,
            'amount': amount
        }
        invoices_list.append(info)

    return invoices_list



DMY_DATE = re.compile(r'\b(\d{2})/(\d{2})/(\d{4})\b')

INVOICE_LINE = re.compile(r"""
    \b(INV-\d{4}-\d{4})\b     # group 1: invoice number, whole word only
    \s+issued\s+
    (\d{4}-\d{2}-\d{2})            # group 2: the whole date as ONE group
    \s+total\s+EUR\s+
    ([\d,]+(?:\.\d+)?)             # group 3: the whole amount; (?:...) adds no group
""", re.VERBOSE | re.IGNORECASE)


def parse_invoices(text: str) -> list[dict]:
    text = DMY_DATE.sub(r'\3-\2-\1', text)        # reorder the groups here
    return [
        {'invoice': inv.upper(), 'date': date, 'amount': float(amount.replace(',', ''))}
        for inv, date, amount in INVOICE_LINE.findall(text)
    ]



# op = parse_invoices(TEXT)
# print(op)
# expected output
# [{'invoice': 'INV-2024-0012', 'date': '2024-11-03', 'amount': 1250.0},
#  {'invoice': 'INV-2024-0013', 'date': '2024-11-05', 'amount': 980.5},
#  {'invoice': 'INV-2024-0015', 'date': '2024-11-15', 'amount': 12.0}]