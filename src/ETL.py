from pathlib import Path
import csv
base_dir=Path(__file__).parent.parent

def extract():
    
    file_path=base_dir/ 'data' / 'raw' / 'input.csv'

    fpath=Path(file_path)
    data=[]
    with fpath.open("r") as f:
        reader=csv.DictReader(f)
        for row in reader:
            data.append(row)
    return data


def transformed(data):
    transformed_data=[]
    for row in data:
        age=int(row['age']) if row['age']!='NaN' else 0
        salary = float(row['salary']) if row['salary'] != 'NaN' else 0.0
    
        annual_bonus = salary * 0.10
        transformed_row = {
            'id': int(row['id']),
            'name': row['name'],
            'age': age,
            'salary': salary,
            'annual_bonus': annual_bonus
        }
        transformed_data.append(transformed_row)
    return transformed_data

def load(data):
    file_path=base_dir/ 'data' / 'output' / 'output.csv'
    with open(file_path, mode='w', newline='') as file:
        fieldnames = ['id', 'name', 'age', 'salary', 'annual_bonus']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for row in data:
            writer.writerow(row)


data=extract()
transformed_data=transformed(data)
load(transformed_data)
print("Data loaded successfully into output.csv")

