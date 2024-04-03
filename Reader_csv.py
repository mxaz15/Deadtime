import csv

def Read_csv(file_name):
    rows = []
    header = []
    with open(file_name, 'r') as file:
        csvreader = csv.reader(file)
        header = next(csvreader)
        for row in csvreader:
            rows.append(row)
    
    file.close()
    return header,rows