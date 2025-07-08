from db import Base
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text, Boolean

class Inscripciones(Base):
        __tablename__ = 'inscripciones'
        id = Column(Integer, primary_key=True)
        curso_id = Column(Integer, ForeignKey("cursos.id"))
        usuario_id = Column(Integer, ForeignKey("usuarios.id"))

        