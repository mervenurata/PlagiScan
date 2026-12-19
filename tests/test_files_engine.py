import pytest
from core.file_reader import read_document
from core.similarity_engine import analyze
def test_txt(): assert read_document('x.txt','ışık'.encode())=='ışık'
@pytest.mark.parametrize('name,data',[('x.pdf',b'bad'),('x.docx',b'bad'),('x.txt',b' '),('x.exe',b'abc')])
def test_invalid(name,data):
    with pytest.raises(ValueError): read_document(name,data)
def test_pdf():
    import fitz
    with fitz.open() as d:
        p=d.new_page(); p.insert_text((50,50),'hello'); raw=d.tobytes()
    assert 'hello' in read_document('x.pdf',raw)
def test_docx():
    from docx import Document
    from io import BytesIO
    d=Document(); d.add_paragraph('hello'); f=BytesIO(); d.save(f); assert read_document('x.docx',f.getvalue())=='hello'
def test_engine():
    result=analyze('a b c','a b d',group=2); scores={r['algoritma']:r['puan'] for r in result['rows']}; assert scores['LCS']==scores['Hirschberg']; assert len(result['hits'])==1
def test_limit(): assert analyze('a '*1100,'b '*1100,selected=['LCS'],kmp=False)['rows'][0]['puan'] is None
