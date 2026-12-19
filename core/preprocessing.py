"""Orijinal karakter aralıklarını koruyan tokenizasyon."""
import re
import unicodedata
from dataclasses import dataclass
TR=set('ve veya ile bir bu şu o da de için ama fakat gibi çok daha en mi mı mu mü olan olarak'.split())
EN=set('the a an and or is are was were to of in on for with as at by be this that it'.split())
@dataclass(frozen=True)
class Token:
    value:str
    start:int
    end:int

def preprocess(text,language='tr',remove_stop=False,stemming=False):
    """Kelime aralıklarını orijinal Unicode metindeki [start,end) olarak korur."""
    stemmer=None
    if stemming and language=='en':
        from nltk.stem import SnowballStemmer
        stemmer=SnowballStemmer('english')
    result=[]
    # Birleşik Unicode işaretleri token içinde tutulur.
    for match in re.finditer(r'[^\W_]+(?:[\u0300-\u036f]+[^\W_]*)*',text,re.UNICODE):
        value=unicodedata.normalize('NFC',match.group())
        if language=='tr': value=value.translate(str.maketrans({'I':'ı','İ':'i'}))
        value=value.casefold()
        if remove_stop and value in (TR if language=='tr' else EN): continue
        if stemmer: value=stemmer.stem(value)
        elif stemming:
            # Basit eğitim amaçlı Türkçe ek kırpma; morfolojik çözümleyici değildir.
            for suffix in ('larımız','lerimiz','lardan','lerden','ların','lerin','lar','ler'):
                if value.endswith(suffix) and len(value)-len(suffix)>=3:
                    value=value[:-len(suffix)]; break
        result.append(Token(value,match.start(),match.end()))
    return result

def values(tokens):
    """Token değerlerini ayrı diziye dönüştürür."""
    return [t.value for t in tokens]
