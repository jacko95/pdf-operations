import PyPDF2

def merge_pdfs_alternatively(pdf1_path, pdf2_path, output_path):
    # Apri i due file PDF
    with open(pdf1_path, "rb") as pdf1_file, open(pdf2_path, "rb") as pdf2_file:
        reader1 = PyPDF2.PdfReader(pdf1_file)
        reader2 = PyPDF2.PdfReader(pdf2_file)
        writer = PyPDF2.PdfWriter()

        # Determina il numero massimo di pagine
        num_pages = max(len(reader1.pages), len(reader2.pages))

        # Aggiungi pagine alternativamente
        for i in range(num_pages):
            if i < len(reader1.pages):
                writer.add_page(reader1.pages[i])
            if i < len(reader2.pages):
                writer.add_page(reader2.pages[i])

        # Salva il nuovo file PDF
        with open(output_path, "wb") as output_file:
            writer.write(output_file)

# Esegui la funzione
merge_pdfs_alternatively('C:/Users/Domenico/Desktop/output_left.pdf', 'C:/Users/Domenico/Desktop/output_right.pdf', 'C:/Users/Domenico/Desktop/merged_output.pdf')
