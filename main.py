#http://127.0.0.1:8000/docs
#uvicorn main:app --reload

from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
import schemas
from database import db_baglanti
app= FastAPI(title="Staj Basvuru Sistemi")
#app=fastapi diyerek api uygulaması başlamış olur

@app.post("/basvurulari",response_model=schemas.BasvuruResponse)
#site.com/basvurular/ adresine POST isteği gelirse altaki fonksiyonu çalıştır
#işlem bitince kullancıya cevap schemas.py deki idsi olan şablonu uygunluğunu garanti eder
def basvuru_olustur(basvuru: schemas.BasvuruCreate):
    baglanti = db_baglanti()
    try:
        with baglanti.cursor() as cursor:
            sql="""INSERT INTO basvurular(sirket_adi,program_adi,durum,notlar)
            VALUES(%s,%s,%s,%s)"""
            degerler=(basvuru.sirket_adi,basvuru.program_adi,basvuru.durum,basvuru.notlar)
            cursor.execute(sql,degerler)
            baglanti.commit()
            yeni_id=cursor.lastrowid
            return {**basvuru.model_dump(), "id": yeni_id}
    finally:
        baglanti.close()

@app.get("/basvurular/", response_model=list[schemas.BasvuruResponse])
def basvurulari_getir():
    baglanti = db_baglanti()
    try:
        with baglanti.cursor() as cursor:
            # Sadece SQL sorgusunu çalıştır ve tüm verileri çek
            sql = "SELECT * FROM basvurular"
            cursor.execute(sql)
            sonuclar = cursor.fetchall()
            
            return sonuclar
    finally:
        baglanti.close()



# CORS İzinlerini Ekleme
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Geliştirme aşamasında her yerden gelen isteği kabul et
    allow_credentials=True,
    allow_methods=["*"],  # GET, POST, PUT, DELETE hepsine izin ver
    allow_headers=["*"],
)