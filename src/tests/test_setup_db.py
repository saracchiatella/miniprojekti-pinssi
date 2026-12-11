import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db_helper import setup_db
from unittest.mock import patch


def test_setup_db_without_existing_tables():

    with patch("db_helper.tables", return_value=[]), \
         patch("db_helper.db.session") as mock_session:

        setup_db()

        mock_session.execute.assert_called()
        mock_session.commit.assert_called()

def test_setup_db_with_existing_tables():

    existing_tables = [
        "book",
        "article",
        "inproceedings"
    ]

    with patch("db_helper.tables", return_value=existing_tables), \
         patch("db_helper.db.session") as mock_session:

        setup_db()

        executed_sql = [
            str(call.args[0])
            for call in mock_session.execute.call_args_list
        ]

        assert "DROP TABLE book" in executed_sql
        assert "DROP TABLE article" in executed_sql
        assert "DROP TABLE inproceedings" in executed_sql
