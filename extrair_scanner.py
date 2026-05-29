import os
import re
from pdf2image import convert_from_path
import pytesseract

# ===== CONFIGURAÇÕES =====
PASTA_PDFS = "pdfs"

# Se estiver no Windows, informe o caminho do tesseract
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Regex comum para Nota Fiscal (ajuste se necessário)
PADRAO_NF = re.compile(r'nota\s*fiscal.*?(\d{6,9})', re.IGNORECASE)

# ==========================

def extrair_nf_do_pdf(caminho_pdf):
    imagens = convert_from_path(caminho_pdf, dpi=300)
    
    for img in imagens:
        texto = pytesseract.image_to_string(img, lang="por")
        match = PADRAO_NF.search(texto)
        if match:
            return match.group(1)
    return None


def main():
    for arquivo in os.listdir(PASTA_PDFS):
        if not arquivo.lower().endswith(".pdf"):
            continue

        caminho_pdf = os.path.join(PASTA_PDFS, arquivo)

        print(f"Processando: {arquivo}")
        nf = extrair_nf_do_pdf(caminho_pdf)

        if nf:
            novo_nome = f"NF_{nf}.pdf"
            novo_caminho = os.path.join(PASTA_PDFS, novo_nome)

            if not os.path.exists(novo_caminho):
                os.rename(caminho_pdf, novo_caminho)
                print(f"✅ Renomeado para {novo_nome}")
            else:
                print(f"⚠️ Arquivo NF_{nf}.pdf já existe")
        else:
            print("❌ Número da NF não encontrado")


if __name__ == "__main__":
    main()
