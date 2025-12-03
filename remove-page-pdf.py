import PyPDF2

def remove_pages(input_pdf_path, output_pdf_path, pages_to_remove):
    with open(input_pdf_path, "rb") as input_file:
        reader = PyPDF2.PdfReader(input_file)
        writer = PyPDF2.PdfWriter()

        # Aggiungi tutte le pagine tranne quelle da rimuovere
        for page_num in range(len(reader.pages)):
            if page_num not in pages_to_remove:
                writer.add_page(reader.pages[page_num])

        # Salva il nuovo PDF
        with open(output_pdf_path, "wb") as output_file:
            writer.write(output_file)

# Esegui la funzione per rimuovere le pagine 2 e 4 (gli indici sono zero-based, quindi 1 e 3)
remove_pages('C:/Users/Domenico/Desktop/input.pdf', 'C:/Users/Domenico/Desktop/output_without_pages.pdf', [1, 2, 247, 248])
