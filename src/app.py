from pathlib import Path

from flask import abort, redirect, render_template, request, jsonify, send_from_directory
from db_helper import reset_db
from config import app, test_env
from bibtex import generate_bibtex
import cites

BIBTEX_OUTPUT_DIR = Path(__file__).resolve().parent.parent / "data" / "bibtex"

@app.route("/")
def index():
    return render_template("index.html", title="home")

@app.route("/add_reference")
def add_reference():
    return render_template("add_reference.html", title="add_reference")

@app.route("/book", methods=["GET", "POST"])
def book():
    if request.method == "POST":
        # muodostetaan lomakkeen kentistä sanakirja:
        book_data = {
            "author": request.form.get("author"),
            "editor": request.form.get("editor"),
            "title": request.form.get("title"),
            "publisher": request.form.get("publisher"),
            "year": request.form.get("year"),
            "edition": request.form.get("edition"),
            "volume": request.form.get("volume"),
            "number": request.form.get("number"),
            "pages": request.form.get("pages"),
            "month": request.form.get("month"),
            "note": request.form.get("note"),
            "doi": request.form.get("doi"),
            "issn": request.form.get("issn"),
            "isbn": request.form.get("isbn"),
            }

        # lisätään kirja tietokantaan:
        cites.add_book(book_data)

        return redirect("/references")
    return render_template("book.html", title="book")

@app.route("/article", methods=["GET", "POST"])
def article():
    if request.method == "POST":
        article_data = {
            "author": request.form.get("author"),
            "title": request.form.get("title"),
            "journal": request.form.get("journal"),
            "year": request.form.get("year"),
            "volume": request.form.get("volume"),
            "number": request.form.get("number"),
            "pages": request.form.get("pages"),
            "month": request.form.get("month"),
            "note": request.form.get("note"),
            "doi": request.form.get("doi"),
            "issn": request.form.get("issn"),
            "zblnumber": request.form.get("zblnumber"),
            "eprint": request.form.get("eprint"),
        }

        cites.add_article(article_data)

        return redirect("/references")
    return render_template("article.html", title="article")

@app.route("/inproceedings", methods=["GET", "POST"])
def inproceedings():
    if request.method == "POST":
        inproceedings_data = {
            "author": request.form.get("author"),
            "title": request.form.get("title"),
            "booktitle": request.form.get("booktitle"),
            "year": request.form.get("year"),
            "editor": request.form.get("editor"),
            "volume": request.form.get("volume"),
            "number": request.form.get("number"),
            "series": request.form.get("series"),
            "pages": request.form.get("pages"),
            "month": request.form.get("month"),
            "address": request.form.get("address"),
            "organization": request.form.get("organization"),
            "publisher": request.form.get("publisher"),
            "note": request.form.get("note"),
            "annote": request.form.get("annote"),
        }

        cites.add_inproceedings(inproceedings_data)

        return redirect("/references")
    return render_template("inproceedings.html", title="inproceedings")


@app.route("/references")
def references():
    all_references = cites.get_references()
    return render_template("references.html", references=all_references, title="references")

@app.route("/reference/<reference_type>/<int:reference_id>")
def reference(reference_type, reference_id):

    reference_data = cites.get_reference(reference_type, reference_id)

    return render_template(
        "reference.html",
        reference=reference_data,
        reference_type=reference_type,
    )

@app.route("/bibtex", methods=["GET", "POST"])
def bibtex():
    all_references = cites.get_references()
    selected_references = request.form.getlist("remove")

    chosen_references = []

    for entry in all_references:
        ref_type = entry["type"]
        ref_id = entry["data"][0]
        reference_id = f"{ref_type}:{ref_id}"

        if reference_id in selected_references:
            chosen_references.append(entry)

    if chosen_references:
        BIBTEX_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for entry in chosen_references:
        ref_type = entry["type"]
        ref_id = entry["data"][0]
        bibtex_text = generate_bibtex(entry)
        with (BIBTEX_OUTPUT_DIR / f"{ref_type}{ref_id}.bib").open("w") as file:
            file.write(bibtex_text)

    return render_template("bibtex.html", references=chosen_references)

@app.route("/bibtex/download/<reference_type>/<int:reference_id>")
def download_bibtex(reference_type, reference_id):
    if reference_type not in {"book", "article", "inproceedings"}:
        abort(404)

    filename = f"{reference_type}{reference_id}.bib"
    return send_from_directory(BIBTEX_OUTPUT_DIR, filename, as_attachment=True)

@app.route("/remove_references", methods=["POST"])
def remove_references():
    all_references = cites.get_references()
    selected_references = request.form.getlist("remove")

    chosen_references = []

    for entry in all_references:
        reference_id = f"{entry['type']}:{entry['data'][0]}"

        if reference_id in selected_references:
            chosen_references.append(entry)

    if chosen_references and request.form.get("confirm") != "1":
        return render_template("confirm_delete.html", references=chosen_references)

    if chosen_references and request.form.get("confirm") == "1":
        cites.remove_references(chosen_references)
        return redirect("/references")

    return redirect("/references")

@app.route("/<reference_type>/edit_reference/<int:reference_id>", methods=["GET", "POST"])
def edit_reference(reference_type, reference_id):
    template_names = {
        "book": "book",
        "article": "article",
        "inproceedings": "inproceedings",
    }

    if request.method == "POST":
        cites.update_reference(reference_type, reference_id, request.form)
        return redirect("/references")

    reference_data = cites.get_reference(reference_type, reference_id)

    return render_template(
        f"{template_names[reference_type]}.html",
        title=f"edit_{reference_type}",
        **{reference_type: reference_data},
    )

@app.route("/search")
def search():
    query = request.args.get("query")
    if query:
        results = cites.search(query)
    else:
        results = cites.get_references()

    return render_template("references.html", query=query, references=results)

#tämä reitti on testausta varten :)
if test_env:
    @app.route("/reset_db")
    def reset_database():
        reset_db()
        return jsonify({ 'message': "db reset" })
