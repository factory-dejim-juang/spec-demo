# count_to_ten

A Python 3.11 script with no runtime dependencies.

```sh
python3.11 count_to_ten.py
```

Prints 1 through 10, one number per line. To use the function without printing:

```python
from count_to_ten import count_to_ten

numbers = count_to_ten()
```

## Tests

```sh
python3.11 -m pip install -r requirements-dev.txt
python3.11 -m pytest -q
```

GitHub Actions runs the tests with Python 3.11 on pushes and pull requests.
