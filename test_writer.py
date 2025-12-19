from custom_csv.writer import CustomCsvWriter

data = [
    ["name", "comment"],
    ["Teja", 'Hello, world'],
    ["Alex", 'He said "Hi"'],
    ["Bob", "Line1\nLine2"]
]

writer = CustomCsvWriter("output.csv")
writer.write_all(data)
writer.close()

print("CSV written successfully")
