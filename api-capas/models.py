from pydantic import BaseModel, Field

class TareaEntrada(BaseModel):
    titulo: str = Field(..., min_length=3)
    descripcion: str = Field(..., min_length=10)
    
class TareaSalida(BaseModel):
    id: int = Field()
    titulo: str = Field()
    descripcion: str = Field()
    completada: bool = Field()