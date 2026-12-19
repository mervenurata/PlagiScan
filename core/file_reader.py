"""Yerel ve sınırlı dosya okuma."""
from pathlib import Path
from io import BytesIO
MAX_BYTES=10*1024*1024
MAX_CHARS=1_000_000

def read_document(name,data):
    """TXT/PDF/DOCX içeriği çıkarır; boş veya bozuk dosyada anlaşılır hata verir."""
    if len(data)>MAX_BYTES: raise ValueError('Dosya 10 MB sınırını aşıyor.')
    suffix=Path(name).suffix.lower()
    try:
        if suffix=='.txt':
            try: text=data.decode('utf-8-sig')
            except UnicodeDecodeError: text=data.decode('cp1254')
        elif suffix=='.pdf':
            import fitz
            with fitz.open(stream=data,filetype='pdf') as doc:
                if doc.needs_pass: raise ValueError('Şifreli PDF desteklenmiyor.')
                if len(doc)>200: raise ValueError('PDF en fazla 200 sayfa olabilir.')
                text='\n'.join(page.get_text() for page in doc)
        elif suffix=='.docx':
            from docx import Document
            from zipfile import ZipFile
            with ZipFile(BytesIO(data)) as z:
                if sum(x.file_size for x in z.infolist())>50*1024*1024: raise ValueError('DOCX açılmış boyutu çok büyük.')
            doc=Document(BytesIO(data)); parts=[p.text for p in doc.paragraphs]
            for table in doc.tables:
                for row in table.rows: parts.append(' '.join(c.text for c in row.cells))
            text='\n'.join(parts)
        else: raise ValueError('Desteklenen biçimler: TXT, PDF, DOCX.')
    except Exception as exc: raise ValueError(f'{name} okunamadı: {exc}') from exc
    if not text.strip(): raise ValueError('Metin çıkarılamadı. Taranmış PDF için OCR gerekir.')
    if len(text)>MAX_CHARS: raise ValueError('Belge 1 milyon karakter sınırını aşıyor.')
    return text
