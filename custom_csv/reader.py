class CustomCsvReader:
    """
    CSV reader with support for quoted fields.
    """

    def __init__(self, file_path, delimiter=","):
        self.file = open(file_path, "r", encoding="utf-8")
        self.delimiter = delimiter

    def __iter__(self):
        return self
    
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.file.close()


    def __next__(self):
        row = []
        field = ""
        in_quotes = False

        while True:
            char = self.file.read(1)

            # End of file
            if not char:
                if field or row:
                    row.append(field)
                    return row
                self.file.close()
                raise StopIteration

            if char == '"':
                next_char = self.file.read(1)

                if in_quotes and next_char == '"':
                    # Escaped quote ("")
                    field += '"'
                else:
                    in_quotes = not in_quotes
                    if next_char:
                        self.file.seek(self.file.tell() - 1)

            elif char == self.delimiter and not in_quotes:
                row.append(field)
                field = ""

            elif char == "\n":
                if in_quotes:
                    field += "\n"
                else:
                    row.append(field)
                    return row


            else:
                field += char
