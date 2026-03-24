import pymysql
def db_baglanti():
  baglanti=pymysql.connect(
      host="bokq9acqhjoi7nh9k9hr-mysql.services.clever-cloud.com",
      user="udtj617klucbyoar",
      password="E3bigKfnX5XPChMDa9IQ",
      database="bokq9acqhjoi7nh9k9hr",
      cursorclass=pymysql.cursors.DictCursor
  )
  return baglanti