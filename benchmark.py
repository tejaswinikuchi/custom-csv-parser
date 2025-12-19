import csv
import timeit
from custom_csv.reader import CustomCsvReader
from custom_csv.writer import CustomCsvWriter


def benchmark_custom_reader():
    reader = CustomCsvReader("big_test.csv")
    for _ in reader:
        pass


def benchmark_std_reader():
    with open("big_test.csv", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for _ in reader:
            pass


def benchmark_custom_writer():
    reader = CustomCsvReader("big_test.csv")
    data = list(reader)

    writer = CustomCsvWriter("custom_out.csv")
    writer.write_all(data)
    writer.close()


def benchmark_std_writer():
    with open("big_test.csv", newline="", encoding="utf-8") as f:
        data = list(csv.reader(f))

    with open("std_out.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(data)


if __name__ == "__main__":
    print("Custom Reader:",
          timeit.timeit(benchmark_custom_reader, number=3))

    print("CSV Reader:",
          timeit.timeit(benchmark_std_reader, number=3))

    print("Custom Writer:",
          timeit.timeit(benchmark_custom_writer, number=3))

    print("CSV Writer:",
          timeit.timeit(benchmark_std_writer, number=3))
