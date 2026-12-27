# URL Query Inspector

Inspect decoded query parameters from a URL or raw query string. The report marks repeated keys and blank values, and points out malformed percent escapes. It parses locally and never sends a network request.

## Requirements

- Python 3.11 or later
- No dependencies or network access

## Usage

```powershell
py url_query_inspector.py "https://example.test/search?q=hello+world&tag=a&tag=b"
py url_query_inspector.py "name=&flag"
```

Form-style decoding treats `+` as a space. Parameter order and duplicates are preserved. Invalid UTF-8 escapes decode with replacement characters, while malformed percent markers are reported by character offset within the query.
Malformed URL authorities are reported as `urlParseError`; if a query delimiter is present, its query parameters are still inspected.

## Tests

```powershell
py -3.12 -m unittest discover -s tests -v
py -3.11 -m unittest discover -s tests -v
```
