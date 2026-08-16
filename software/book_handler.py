import os
# importing required modules
from pypdf import PdfReader
from unidecode import unidecode
# python (ie not circuit python)
# to reduce RAM usage on-device we will break up large books into chunks, or smaller files, so we only load a little .txt file at any time.

def convert_txt(path_to_book='book.txt', title='Example_Book', save_path='software/books/'):
    with open(path_to_book, 'r') as source:
        content = source.read()
        lines = content.splitlines()
        counter = 0; chunks = 1;
        book = open(f"{save_path}{title}_{chunks}.txt", 'w')
        text = ""
        for line in lines:
            text += (f"\n{line}")
            counter += 1
            if counter == 1000:
                chunks += 1; counter = 0
                book.write(text)
                book.close()
                text = ""
                book = open(f"{save_path}{title}_{chunks}.txt", 'w')
        book.close()
            
def convert_pdf(path_to_book='book.pdf', title='Example_Book', save_path='software/books/'):
    reader = PdfReader(path_to_book)
    counter = 0; chunks = 1;
    book = open(f"{save_path}{title}_{chunks}.txt", 'w')
    text = ""
    for page in reader.pages:
        text += f"{page.extract_text()} \n"
        text = unidecode(text)
        counter += 1
        if counter == 35:
            chunks += 1; counter = 0
            book.write(text)
            book.close()
            text = ""
            book = open(f"{save_path}{title}_{chunks}.txt", 'w')

