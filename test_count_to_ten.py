import subprocess
import sys
from pathlib import Path

from count_to_ten import count_to_ten


def test_count_to_ten_returns_numbers():
    result = count_to_ten()
    assert result == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert isinstance(result, list)
    assert all(type(number) is int for number in result)


def test_count_to_ten_returns_fresh_list():
    count_to_ten().clear()
    assert count_to_ten() == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


def test_script_prints_one_number_per_line():
    result = subprocess.run(
        [sys.executable, str(Path(__file__).with_name("count_to_ten.py"))],
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout == "1\n2\n3\n4\n5\n6\n7\n8\n9\n10\n"
    assert result.stderr == ""


def test_import_does_not_print():
    result = subprocess.run(
        [sys.executable, "-c", "import count_to_ten"],
        cwd=Path(__file__).parent,
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout == ""
    assert result.stderr == ""
