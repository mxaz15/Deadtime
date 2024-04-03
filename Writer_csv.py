import csv

def Write_csv(file_name,header, data):
    with open(file_name, 'w', newline="") as file:
        csvwriter = csv.writer(file)
        csvwriter.writerow(header)
        csvwriter.writerows(data)
        file.close()