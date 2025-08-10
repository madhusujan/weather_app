import csv
from typing import Dict, List, Union, IO

def read_csv(source: Union[str, IO[bytes], IO[str]]) -> List[Dict[str, str]]:
    def _iter_lines(s):
        if hasattr(s, "read"):
            first = s.read(0)
            s.seek(0)
            if isinstance(first, (bytes, bytearray)):
                return (line.decode("utf-8") for line in s)
            return s
        return open(s, newline="", encoding="utf-8")

    rows: List[Dict[str, str]] = []
    handle = _iter_lines(source)
    close_it = isinstance(source, str)
    try:
        reader = csv.DictReader(handle)
        for row in reader:
            rows.append(dict(row))
    finally:
        if close_it:
            handle.close()
    return rows
