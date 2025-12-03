import PyPDF2

def insert_page_at(input_pdf_path, page_to_add_path, output_pdf_path, position):
    # Apri i file PDF
    with open(input_pdf_path, "rb") as input_file, open(page_to_add_path, "rb") as page_file:
        reader = PyPDF2.PdfReader(input_file)
        page_reader = PyPDF2.PdfReader(page_file)
        writer = PyPDF2.PdfWriter()

        # Verifica se la posizione è valida
        if position < 0 or position > len(reader.pages):
            raise IndexError("La posizione è fuori dal range")

        # Inserisci le pagine del PDF di input nel writer
        for page_num in range(len(reader.pages) + 1):
            if page_num == position:
                # Aggiungi la pagina da inserire nella posizione specificata
                writer.add_page(page_reader.pages[0])
            if page_num < len(reader.pages):
                # Aggiungi le altre pagine del PDF di input
                writer.add_page(reader.pages[page_num])

        # Salva il nuovo PDF
        with open(output_pdf_path, "wb") as output_file:
            writer.write(output_file)

# Esegui la funzione per inserire la pagina nella posizione desiderata (ad esempio, posizione 2)
insert_page_at('C:/Users/Domenico/Desktop/input.pdf', 'C:/Users/Domenico/Desktop/page_to_add.pdf', 'C:/Users/Domenico/Desktop/output_with_inserted_page.pdf', 245)
