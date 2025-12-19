class CustomCsvWriter:
    """
    CSV writer implemented from scratch.
    """

    def __init__(self, file_path, delimiter=","):
        self.file = open(file_path, "w", encoding="utf-8", newline="")
        self.delimiter = delimiter

    def _needs_quotes(self, field):
        return (
            self.delimiter in field
            or '"' in field
            or "\n" in field
        )

    def _escape_field(self, field):
        field = str(field)
        if self._needs_quotes(field):
            field = field.replace('"', '""')
            field = f'"{field}"'
        return field

    def write_row(self, row):
        escaped_fields = [
            self._escape_field(field) for field in row
        ]
        line = self.delimiter.join(escaped_fields)
        self.file.write(line + "\n")

    def write_all(self, rows):
        for row in rows:
            self.write_row(row)

    def close(self):
        self.file.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

