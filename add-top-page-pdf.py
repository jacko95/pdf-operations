import PyPDF2
from PyPDF2.generic import RectangleObject

def add_page_to_top(input_pdf_path, output_pdf_path, page_to_add_path=None):
    writer = PyPDF2.PdfWriter()

    # Se c'è un PDF da cui prendere la pagina, leggilo
    if page_to_add_path:
        with open(page_to_add_path, "rb") as page_file:
            page_reader = PyPDF2.PdfReader(page_file)
            page_to_add = page_reader.pages[0]
            writer.add_page(page_to_add)
    else:
        # Se non c'è un PDF da cui prendere la pagina, creane una nuova vuota
        page_to_add = PyPDF2.PageObject.create_blank_page(width=595, height=842)  # A4 size
        writer.add_page(page_to_add)

    # Leggi il PDF di input e aggiungi tutte le sue pagine al writer
    with open(input_pdf_path, "rb") as input_file:
        reader = PyPDF2.PdfReader(input_file)
        for page in reader.pages:
            writer.add_page(page)

    # Salva il nuovo PDF con la pagina aggiunta in cima
    with open(output_pdf_path, "wb") as output_file:
        writer.write(output_file)

# Esegui la funzione
add_page_to_top('C:/Users/Domenico/Desktop/input.pdf', 'C:/Users/Domenico/Desktop/output_with_top_page.pdf', 'C:/Users/Domenico/Desktop/page_to_add.pdf')
