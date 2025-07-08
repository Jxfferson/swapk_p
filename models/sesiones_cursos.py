from db import Base
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text, Boolean

class Sesioncursos(Base):
        __tablename__ = 'Sesioncurso'
        id = Column(Integer, primary_key=True)
        cursos_id = Column(Integer, ForeignKey('cursos.id'))
        titulo = Column(String(255))
        fecha_hora = Column(DateTime)