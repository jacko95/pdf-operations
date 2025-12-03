import PyPDF2

def split_pdf_vertically(input_path, output_path_left, output_path_right):
    # Apri il file PDF esistente
    with open(input_path, "rb") as input_file:
        reader = PyPDF2.PdfReader(input_file)
        writer_left = PyPDF2.PdfWriter()
        writer_right = PyPDF2.PdfWriter()

        for page_num in range(len(reader.pages)):
            original_page = reader.pages[page_num]
            width = original_page.mediabox.width
            height = original_page.mediabox.height

            # Crea una nuova pagina per la metà sinistra
            left_page = PyPDF2.PageObject.create_blank_page(width=width / 2, height=height)
            left_page.merge_page(original_page)
            left_page.mediabox.upper_right = (width / 2, height)
            writer_left.add_page(left_page)

            # Crea una nuova pagina per la metà destra
            right_page = PyPDF2.PageObject.create_blank_page(width=width / 2, height=height)
            right_page.merge_page(original_page)
            right_page.mediabox.lower_left = (width / 2, 0)
            right_page.mediabox.upper_right = (width, height)
            writer_right.add_page(right_page)

        # Salva i nuovi file PDF
        with open(output_path_left, "wb") as output_file_left:
            writer_left.write(output_file_left)
        
        with open(output_path_right, "wb") as output_file_right:
            writer_right.write(output_file_right)

# Esegui la funzione
split_pdf_vertically('C:/Users/Domenico/Desktop/input.pdf', 'C:/Users/Domenico/Desktop/output_left.pdf', 'C:/Users/Domenico/Desktop/output_right.pdf')
