import PyPDF2

def extract_page(input_path, page_number, output_path):
    # Apri il file PDF esistente
    with open(input_path, "rb") as input_file:
        reader = PyPDF2.PdfReader(input_file)
        writer = PyPDF2.PdfWriter()

        # Verifica se il numero di pagina è valido
        if page_number < 0 or page_number >= len(reader.pages):
            raise IndexError("Il numero di pagina è fuori dal range")

        # Estrai la pagina specifica
        page = reader.pages[page_number]
        writer.add_page(page)

        # Salva la pagina estratta in un nuovo file PDF
        with open(output_path, "wb") as output_file:
            writer.write(output_file)

# Esegui la funzione per estrarre la pagina 1 (indice 0, perché è zero-based)
extract_page('C:/Users/Domenico/Desktop/input.pdf', 123, 'C:/Users/Domenico/Desktop/extracted_page.pdf')
