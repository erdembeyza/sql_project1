import pymysql
def db_baglanti():
  baglanti=pymysql.connect(
      host="localhost",
      user="root",
      password="sifre",
      database="staj_basvurulari",
      cursorclass=pymysql.cursors.DictCursor
  )
  return baglanti