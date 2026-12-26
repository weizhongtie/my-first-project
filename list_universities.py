import argparse
import csv
from pathlib import Path


def normalize_province(value):
    value = value.strip()
    for suffix in ("壮族自治区", "回族自治区", "维吾尔自治区", "自治区", "省", "市"):
        if value.endswith(suffix):
            return value[: -len(suffix)]
    return value


def list_universities(csv_path, province):
    with csv_path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        required_columns = {"name", "province"}
        if not reader.fieldnames or not required_columns.issubset(reader.fieldnames):
            raise ValueError("CSV must include 'name' and 'province' columns.")

        matches = []
        for row_number, row in enumerate(reader, start=2):
            name = (row.get("name") or "").strip()
            row_province = (row.get("province") or "").strip()
            if not name or not row_province:
                raise ValueError(f"CSV row {row_number} is missing a name or province.")

            country = (row.get("country") or "China").strip().lower()
            if (
                country in {"china", "中国", "cn"}
                and normalize_province(row_province) == normalize_province(province)
            ):
                matches.append(name)
    return sorted(set(matches))


def main():
    parser = argparse.ArgumentParser(
        description="List Chinese universities in a chosen province."
    )
    parser.add_argument(
        "province",
        nargs="?",
        help="Province to search, for example Zhejiang or 浙江省.",
    )
    parser.add_argument(
        "--csv",
        type=Path,
        default=Path(__file__).with_name("universities.csv"),
        help="CSV data file (default: universities.csv beside this script).",
    )
    args = parser.parse_args()

    province = args.province or input("Enter a province: ").strip()
    if not province:
        parser.error("A province is required.")
    if not args.csv.is_file():
        parser.error(f"CSV file not found: {args.csv}")

    universities = list_universities(args.csv, province)
    if universities:
        print(f"Universities in {province}:")
        for university in universities:
            print(f"- {university}")
    else:
        print(f"No universities found for {province}. Check the CSV data.")


if __name__ == "__main__":
    main()
