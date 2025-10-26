# Como o módulo 'docx2pdf' não está disponível neste ambiente,
# usaremos uma alternativa: converter para PDF com python-docx + pypandoc.

import pypandoc

# Definir o caminho de entrada e saída
docx_path = "/mnt/data/Cronograma_ENEM_2025_Completo.docx"
pdf_path = "/mnt/data/Cronograma_ENEM_2025_Completo.pdf"

# Converter para PDF usando pypandoc
pypandoc.convert_file(docx_path, 'pdf', outputfile=pdf_path)

pdf_path