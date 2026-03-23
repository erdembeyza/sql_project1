#kullanıcıdan gelen verinin veri kurallarına uygunluğunu ölçer

from pydantic import BaseModel
from typing import Optional

class BasvuruBase(BaseModel):
#sisteme başvuru eklenecekse formata uymalıdır
  sirket_adi: str
  program_adi: str
  durum: Optional[str]= "değerlendiriliyor" 
#durum bilgisi belli edilmese bile değerlendiriliyor olacak otomatiktir
  notlar: Optional[str]= None
#boş bırakılabilir
"----------"
class BasvuruCreate(BasvuruBase):
  pass
class BasvuruResponse(BasvuruBase):
  id: int
  #verileri okurken bu id num görün
