from db import Base
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text, Boolean


class Disponibilidad(Base):
    __tablename__ = 'disponibilidad'

    id = Column(Integer, primary_key=True, autoincrement=True)
    usuario_id = Column(Integer, ForeignKey('usuarios.id'))  
    tipo_Disponibilidad = Column(String