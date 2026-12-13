from pathlib import Path
from regex_and_files import parse_invoices

def extract_folder(folder: Path, out: Path) -> int:
    number_of_invoices = 0
    if not folder.is_dir():
        raise FileNotFoundError(f"Invoice folder not found: {folder}")

    with open(out, 'w', encoding='UTF-8') as o:
        o.write('invoice,date,amount,source_file\n')

        for file in sorted(folder.glob('*.txt')):
            content = file.read_text(encoding='UTF-8')
            parsed_info = parse_invoices(content)
            number_of_invoices += len(parsed_info)
            for info in parsed_info:
                o.write(f"{info['invoice']},{info['date']},{info['amount']},{file.name}\n")

    return number_of_invoices


if __name__ == '__main__':
    input_path = Path.cwd() / 'invoices'
    output_path = Path.cwd() / 'output/invoices.csv'
    print(extract_folder(input_path, output_path))