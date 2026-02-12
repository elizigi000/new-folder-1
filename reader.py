import csv
import config


path = config.csv_path

def csv_reader():
    try:
        with open(path,mode="+r",encoding="utf-8") as f1:
            content = list(csv.DictReader(f1))
            return content

    except Exception as e1:
        return f"Error: {e1}"

