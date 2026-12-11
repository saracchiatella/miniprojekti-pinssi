import pytest
import sys
import os
from types import SimpleNamespace

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app
from unittest.mock import patch
from bibtex import generate_bibtex
import cites

@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


class TestBook:

    def test_book_page_opens(self, client):
        response = client.get("/book")

        assert response.status_code == 200


    def test_book_post_calls_add_book(self, client):

        with patch("app.cites.add_book") as mock_add_book:

            response = client.post(
                "/book",
                data={
                    "author": "Mörökölli",
                    "title": "Pökkelöpölli",
                    "year": "2026"
                }
            )

            mock_add_book.assert_called_once()

            assert response.status_code == 302


    def test_book_post_sends_correct_data(self, client):

        with patch("app.cites.add_book") as mock_add_book:

            client.post(
                "/book",
                data={
                    "author": "Källi Käärme",
                    "title": "Python-opas"
                }
            )

            mock_add_book.assert_called_once()

            sent_data = mock_add_book.call_args[0][0]

            assert sent_data["author"] == "Källi Käärme"
            assert sent_data["title"] == "Python-opas"

    def test_references_calls_get_references(self, client):

        with patch("app.cites.get_references") as mock_get:

            mock_get.return_value = []

            response = client.get("/references")

            mock_get.assert_called_once()

            assert response.status_code == 200

    def test_references_builds_reference_detail_link(self, client):
        reference = SimpleNamespace(id=1, title="Test Book", author="Test Author", year=2024)

        with patch("app.cites.get_references", return_value=[
            {"type": "book", "data": reference}
        ]):
            response = client.get("/references")

        assert response.status_code == 200
        assert b'href="/reference/book/1"' in response.data


class TestArticle:

    def test_article_page_opens(self, client):
        response = client.get("/article")

        assert response.status_code == 200

    def test_article_post_calls_add_article(self, client):

        with patch("app.cites.add_article") as mock_add_article:

            response = client.post(
                "/article",
                data={
                    "author": "Maija Meikäläinen",
                    "title": "Kesä",
                    "journal": "Helsingin Sanomat",
                    "year": "2025"
                }
            )

            mock_add_article.assert_called_once()

            assert response.status_code == 302

    def test_article_post_sends_correct_data(self, client):

        with patch("app.cites.add_article") as mock_add_article:

            client.post(
                "/article",
                data={
                    "author": "Maija Meikäläinen",
                    "title": "Kesä",
                    "journal": "Helsingin Sanomat",
                    "year": "2025"
                }
            )

            mock_add_article.assert_called_once()

            sent_data = mock_add_article.call_args[0][0]

            assert sent_data["author"] == "Maija Meikäläinen"
            assert sent_data["title"] == "Kesä"
            assert sent_data["journal"] == "Helsingin Sanomat"
            assert sent_data["year"] == "2025"


class TestInproceedings:

    def test_inproceedings_page_opens(self, client):
        response = client.get("/inproceedings")

        assert response.status_code == 200

    def test_inproceedings_post_calls_add_inproceedings(self, client):

        with patch("app.cites.add_inproceedings") as mock_add:

            response = client.post(
                "/inproceedings",
                data={
                    "author": "Aino Asiantuntija",
                    "title": "Tärkeä konferenssi",
                    "booktitle": "Kaikkien asioiden konferenssi",
                    "year": "2012"
                }
            )

            mock_add.assert_called_once()

            assert response.status_code == 302

    def test_inproceedings_post_sends_correct_data(self, client):

        with patch("app.cites.add_inproceedings") as mock_add:

            client.post(
                "/inproceedings",
                data={
                    "author": "Aino Asiantuntija",
                    "title": "Tärkeä konferenssi",
                    "booktitle": "Kaikkien asioiden konferenssi",
                    "year": "2012"
                }
            )

            mock_add.assert_called_once()

            sent_data = mock_add.call_args[0][0]

            assert sent_data["author"] == "Aino Asiantuntija"
            assert sent_data["title"] == "Tärkeä konferenssi"
            assert sent_data["booktitle"] == "Kaikkien asioiden konferenssi"
            assert sent_data["year"] == "2012"

class TestBibtex:

    def test_selected_bibtex_is_written_to_output_directory(self, client, tmp_path, monkeypatch):
        reference = {"type": "article", "data": (3,)}
        output_dir = tmp_path / "bibtex"
        monkeypatch.setattr("app.BIBTEX_OUTPUT_DIR", output_dir)

        with patch("app.cites.get_references", return_value=[reference]), \
                patch("app.generate_bibtex", return_value="@article{article3,\n}"):
            response = client.post("/bibtex", data={"remove": "article:3"})

        assert response.status_code == 200
        assert (output_dir / "article3.bib").read_text() == "@article{article3,\n}"
        assert b"/bibtex/download/article/3" in response.data

        download_response = client.get("/bibtex/download/article/3")

        assert download_response.status_code == 200
        assert download_response.data.replace(b"\r\n", b"\n") == b"@article{article3,\n}"
        assert "attachment" in download_response.headers["Content-Disposition"]

    def test_generate_bibtex_book(self):
        data = SimpleNamespace(
            id=1,
            author="Test Author",
            editor=None,
            title="Test Book",
            publisher="Test Publisher",
            year=2024,
            edition=None,
            volume=None,
            number=None,
            pages=None,
            month=None,
            note=None,
            doi=None,
            issn=None,
            isbn=None
        )

        reference = {
            "type": "book",
            "data": data
        }

        result = generate_bibtex(reference)

        assert "@book{book1," in result
        assert "author = {Test Author}" in result
        assert "title = {Test Book}" in result
        assert "publisher = {Test Publisher}" in result
        assert "year = {2024}" in result

    def test_generate_bibtex_article(self):
        data = SimpleNamespace(
            id=2,
            author="Maija Meikäläinen",
            title="Testiartikkeli",
            journal="Testilehti",
            year=2025,
            volume="10",
            number=None,
            pages=None,
            month=None,
            note=None,
            doi="10.1234/test",
            issn=None,
            zblnumber=None,
            eprint=None
        )

        reference = {
            "type": "article",
            "data": data
        }

        result = generate_bibtex(reference)

        assert "@article{article2," in result
        assert "author = {Maija Meikäläinen}" in result
        assert "title = {Testiartikkeli}" in result
        assert "journal = {Testilehti}" in result
        assert "doi = {10.1234/test}" in result

    def test_generate_bibtex_inproceedings(self):
        data = SimpleNamespace(
            id=3,
            author="Maija Meikäläinen",
            title="Testijulkaisu",
            booktitle=None,
            year=2025,
            editor=None,
            volume=None,
            number=None,
            series=None,
            pages=None,
            month=None,
            address=None,
            organization=None,
            publisher=None,
            note=None,
            annote=None
        )

        reference = {
            "type": "inproceedings",
            "data": data
        }

        result = generate_bibtex(reference)

        assert "@inproceedings{inproceedings3," in result
        assert "author = {Maija Meikäläinen}" in result
        assert "title = {Testijulkaisu}" in result
        assert "year = {2025}" in result
        assert "booktitle=" not in result

        
class TestCites:

    def test_add_book(self):

        data = {
            "author": "Testi",
            "title": "Testikirja",
            "publisher": "Testijulkaisija",
            "year": 2024
        }

        with patch("cites.db.session") as mock_session:

            cites.add_book(data)

            mock_session.execute.assert_called_once()
            mock_session.commit.assert_called_once()

    def test_add_article(self):
        data = {
            "author": "Testi",
            "title": "Testi Artikkeli",
            "journal": "Testilehti",
            "year": 2024
        }

        with patch("cites.db.session") as mock_session:
            cites.add_article(data)

            mock_session.execute.assert_called_once()
            mock_session.commit.assert_called_once()

    def test_add_inproceedings(self):
        data = {
            "author": "Testi",
            "title": "Testijulkaisu",
            "booktitle": "Testikonferenssi",
            "year": 2024
        }

        with patch("cites.db.session") as mock_session:
            cites.add_inproceedings(data)

            mock_session.execute.assert_called_once()
            mock_session.commit.assert_called_once()

    def test_get_references(self):
        book = (1, "Author", "Book title")
        article = (2, "Author", "Article title")
        inproceedings = (3, "Author", "Paper title")

        with patch("cites.db.session") as mock_session:
            mock_session.execute.side_effect = [
                [book],
                [article],
                [inproceedings]
            ]

            result = cites.get_references()

            assert len(result) == 3
            assert result[0]["type"] == "book"
            assert result[1]["type"] == "article"
            assert result[2]["type"] == "inproceedings"
            mock_session.execute.assert_called()

            
    def test_get_reference(self):
        expected_reference = {
            "id": 1,
            "author": "Test Author",
            "title": "Test Book",
            "year": 2024
        }

        with patch("cites.db.session") as mock_session:
            mock_session.execute.return_value.mappings.return_value.first.return_value = expected_reference

            result = cites.get_reference("book", 1)

            assert result == expected_reference
            mock_session.execute.assert_called_once()

    def test_update_reference(self):
        data = {
            "author": "uusi kirjailija",
            "title": "uusi kirja",
            "publisher": "uusi julkaisija",
            "year": 2025
            }

        with patch("cites.db.session") as mock_session:
            cites.update_reference("book", 1, data)

            mock_session.execute.assert_called_once()
            mock_session.commit.assert_called_once()

            parameters = mock_session.execute.call_args[0][1]

            assert parameters["id"] == 1
            assert parameters["title"] == "uusi kirja"
            assert parameters["author"] == "uusi kirjailija"
        
    def test_remove_references(self):
        chosen_references = [
            {
                "type": "book",
                "data": (1, "Testikirjailija", "Testikirja")
            },
            {
                "type": "article",
                "data": (2, "Testikirjoittaja", "Testiartikkeli")
            }
        ]

        with patch("cites.db.session") as mock_session:
            cites.remove_references(chosen_references)

            assert mock_session.execute.call_count == 2
            mock_session.commit.assert_called_once()

            first_call = mock_session.execute.call_args_list[0]
            second_call = mock_session.execute.call_args_list[1]

            assert first_call[0][1] == {"id": 1}
            assert second_call[0][1] == {"id": 2}

    def test_search(self):
        book = (1, "Testikirjailija", "Pythonkirja")
        article = (2, "Testikirjoittaja", "Pythonartikkeli")

        with patch("cites.db.session") as mock_session:
            mock_session.execute.side_effect = [
                [book],
                [article],
                []
            ]

            result = cites.search("Python")

            assert len(result) == 2

            assert result[0]["type"] == "book"
            assert result[0]["data"] == book

            assert result[1]["type"] == "article"
            assert result[1]["data"] == article

            assert mock_session.execute.call_count == 3


class TestSearch:
    def test_search_with_query(self, client):
        with patch("app.cites.search") as mock_search:
            mock_search.return_value = []

            response = client.get("/search?query=Python")

            mock_search.assert_called_once_with("Python")
            assert response.status_code == 200

    def test_search_without_query(self, client):
        with patch("app.cites.get_references") as mock_get:
            mock_get.return_value = []

            response = client.get("/search")

            mock_get.assert_called_once()
            assert response.status_code == 200

class TestEditReference:
    def test_edit_reference_post(self, client):
        with patch("app.cites.update_reference") as mock_update:
            response = client.post(
                "/book/edit_reference/1",
                data={
                    "author": "Uusi kirjailija",
                    "title": "Uusi kirja",
                    "year": "2026"
                }
            )

            mock_update.assert_called_once()
            assert response.status_code == 302
            assert response.location.endswith("/references")
