from pypdf import PdfReader

caminho_pdf = "C:/Users/luan.lira/Downloads/20052026scan-1.pdf"   #C:/Users/luan.lira/Python/automacao/manipular_arquivos_pastas/pdfs/


reader = PdfReader(caminho_pdf)
number_of_pages = len(reader.pages)
print(number_of_pages)
page = reader.pages[0]
page_convert = page.pdf()
text = page.extract_text()
print(text)


