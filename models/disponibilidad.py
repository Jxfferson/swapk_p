from db import Base
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text, Boolean, Enum as SqlEnum
from enum import Enum
class Tipo_Disponibilidad(str, Enum):
    Virtual = "Virtual"
    Presencial = "Presencial"
    Hibrido = "Hibrido"
class Disponibilidad(Base):
    __tablename__ = 'disponibilidad'

    id = Column(Integer, primary_key=True, autoincrement=True)
    usuario_id = Column(Integer, ForeignKey('usuarios.id'))  
    tipo_Disponibilidad = Column(SqlEnum(Tipo_Disponibilidad), default=Tipo_Disponibilidad.Virtual)
