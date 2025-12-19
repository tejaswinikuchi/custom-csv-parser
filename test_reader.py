from custom_csv.reader import CustomCsvReader

reader = CustomCsvReader("test.csv")

for row in reader:
    print(row)
