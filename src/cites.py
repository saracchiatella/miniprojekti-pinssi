
from sqlalchemy import text

from config import db


REFERENCE_FIELDS = {
    "book": (
        "author", "editor", "title", "publisher", "year", "edition",
        "volume", "number", "pages", "month", "note", "doi", "issn", "isbn",
    ),
    "article": (
        "author", "title", "journal", "year", "volume", "number", "pages",
        "month", "note", "doi", "issn", "zblnumber", "eprint",
    ),
    "inproceedings": (
        "author", "title", "booktitle", "year", "editor", "volume", "number",
        "series", "pages", "month", "address", "organization", "publisher",
        "note", "annote",
    ),
}

REFERENCE_SELECT_QUERIES = {
    "book": text("SELECT * FROM book WHERE id = :id"),
    "article": text("SELECT * FROM article WHERE id = :id"),
    "inproceedings": text("SELECT * FROM inproceedings WHERE id = :id"),
}

REFERENCE_UPDATE_QUERIES = {
    reference_type: text(
        f"UPDATE {reference_type} SET "
        f"{', '.join(f'{field} = :{field}' for field in fields)} WHERE id = :id"
    )
    for reference_type, fields in REFERENCE_FIELDS.items()
}


def add_book(book_data):
    sql = text("""
        INSERT INTO book (
            author,
            editor,
            title,
            publisher,
            year,
            edition,
            volume,
            number,
            pages,
            month,
            note,
            doi,
            issn,
            isbn
        )
        VALUES (
            :author,
            :editor,
            :title,
            :publisher,
            :year,
            :edition,
            :volume,
            :number,
            :pages,
            :month,
            :note,
            :doi,
            :issn,
            :isbn
        )
    """)

    db.session.execute(sql, book_data)
    db.session.commit()


def add_article(article_data):
    sql = text("""
        INSERT INTO article (
            author,
            title,
            journal,
            year,
            volume,
            number,
            pages,
            month,
            note,
            doi,
            issn,
            zblnumber,
            eprint
        )
        VALUES (
            :author,
            :title,
            :journal,
            :year,
            :volume,
            :number,
            :pages,
            :month,
            :note,
            :doi,
            :issn,
            :zblnumber,
            :eprint
        )
    """)

    db.session.execute(sql, article_data)
    db.session.commit()


def add_inproceedings(inproceedings_data):
    sql = text("""
        INSERT INTO inproceedings (
            author,
            title,
            booktitle,
            year,
            editor,
            volume,
            number,
            series,
            pages,
            month,
            address,
            organization,
            publisher,
            note,
            annote
        )
        VALUES (
            :author,
            :title,
            :booktitle,
            :year,
            :editor,
            :volume,
            :number,
            :series,
            :pages,
            :month,
            :address,
            :organization,
            :publisher,
            :note,
            :annote
        )
    """)

    db.session.execute(sql, inproceedings_data)
    db.session.commit()


def get_references():
    references = []

    sql = text("SELECT * FROM book ORDER BY id")
    result = db.session.execute(sql)
    for reference in result:
        references.append({
            "type": "book",
            "data": reference
        })

    sql = text("SELECT * FROM article ORDER BY id")
    result = db.session.execute(sql)
    for reference in result:
        references.append({
            "type": "article",
            "data": reference
        })

    sql = text("SELECT * FROM inproceedings ORDER BY id")
    result = db.session.execute(sql)
    for reference in result:
        references.append({
            "type": "inproceedings",
            "data": reference
        })

    return references


def get_reference(reference_type, reference_id):
    sql = REFERENCE_SELECT_QUERIES[reference_type]
    result = db.session.execute(sql, {"id": reference_id}).mappings().first()
    return result

def update_reference(reference_type, reference_id, form_data):
    fields = REFERENCE_FIELDS[reference_type]
    values = {field: form_data.get(field) for field in fields}
    sql = REFERENCE_UPDATE_QUERIES[reference_type]
    values["id"] = reference_id
    db.session.execute(sql, values)
    db.session.commit()

def remove_references(chosen_references):
    for reference in chosen_references:
        table = reference["type"]

        sql = text(f"DELETE FROM {table} WHERE id = :id")
        db.session.execute(sql, {"id": reference["data"][0]})

    db.session.commit()

def search(query):
    search_term = f"%{query}%"

    results = []

    sql = text("""
        SELECT * FROM book
        WHERE LOWER(author) LIKE LOWER(:query)
            OR LOWER(title) LIKE LOWER(:query)
            OR LOWER(publisher) LIKE LOWER(:query)
            OR CAST(year AS TEXT) LIKE LOWER(:query)
    """)

    for reference in db.session.execute(sql, {"query": search_term}):
        results.append({
            "type": "book",
            "data": reference
        })

    sql = text("""
        SELECT * FROM article
        WHERE LOWER(author) LIKE LOWER(:query)
            OR LOWER(title) LIKE LOWER(:query)
            OR LOWER(journal) LIKE LOWER(:query)
            OR CAST(year AS TEXT) LIKE LOWER(:query)
    """)

    for reference in db.session.execute(sql, {"query": search_term}):
        results.append({
            "type": "article",
            "data": reference
        })

    sql = text("""
        SELECT * FROM inproceedings
        WHERE LOWER(author) LIKE LOWER(:query)
            OR LOWER(title) LIKE LOWER(:query)
            OR LOWER(booktitle) LIKE LOWER(:query)
            OR CAST(year AS TEXT) LIKE LOWER(:query)
    """)

    for reference in db.session.execute(sql, {"query": search_term}):
        results.append({
            "type": "inproceedings",
            "data": reference
        })

    return results
