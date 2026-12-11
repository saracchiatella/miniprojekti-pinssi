def generate_bibtex(reference):
    reference_type = reference["type"]
    data = reference["data"]

    fields = {
        "book": [
            "author", "editor", "title", "publisher", "year",
            "edition", "volume", "number", "pages", "month",
            "note", "doi", "issn", "isbn"
        ],
        "article": [
            "author", "title", "journal", "year", "volume",
            "number", "pages", "month", "note", "doi",
            "issn", "zblnumber", "eprint"
        ],
        "inproceedings": [
            "author", "title", "booktitle", "year", "editor",
            "volume", "number", "series", "pages", "month",
            "address", "organization", "publisher", "note", "annote"
        ]
    }

    bibtex = f"@{reference_type}{{{reference_type}{data.id},\n"

    for field in fields[reference_type]:
        value = getattr(data, field)

        if value:
            bibtex += f"    {field} = {{{value}}},\n"

    bibtex = bibtex.rstrip(",\n")
    bibtex += "\n}"

    return bibtex
