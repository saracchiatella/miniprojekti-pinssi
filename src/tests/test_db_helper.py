import sys
import os
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db_helper import tables


def test_tables():
    expected_tables = [
        ("book",),
        ("article",),
        ("inproceedings",)
    ]

    with patch("db_helper.db.session") as mock_session:
        mock_session.execute.return_value.fetchall.return_value = expected_tables

        result = tables()

        assert result == [
            "book",
            "article",
            "inproceedings"
        ]

        mock_session.execute.assert_called_once()
