import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db_helper import reset_db
from unittest.mock import patch


def test_reset_db():
    with patch("db_helper.db.session") as mock_session:

        reset_db()

        assert mock_session.execute.call_count == 4
        mock_session.commit.assert_called_once()
