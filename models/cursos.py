from db import Base
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text, Boolean, Enum as SqlEnum
from enum import Enum
from datetime import datetime

class CategoriaCurso(str, Enum):
    Ninguno = "Ninguno"
    Tecnologia = "Tecnologia"
    Idiomas = "Idiomas"
    Diseño_Artes = "Diseño y Artes"
    Ciencias_Sociales  = "Ciencias Sociales"
    Ciencias  = "Ciencias"
    Habilidades_Practicas = "Habilidades Practicas"
    Desarrollo_Personal = "Desarrollo Personal"

class Cursos(Base):
    __tablename__ = 'cursos'

    id = Column(Integer, primary_key=True)
    titulo = Column(String(100), nullable=False)
    descripcion = Column(Text)
    categoria = Column(SqlEnum(CategoriaCurso), default=CategoriaCurso.Ninguno, nullable=False)
    creador_id = Column(Integer, ForeignKey('usuarios.id'), nullable=False)
    habilidad_ofrecida_id = Column(Integer, ForeignKey('habilidades.id'), nullable=False)
    fecha_inicio = Column(DateTime)
    fecha_cierre = Column(DateTime)
    disponibilidad = Column(Integer, ForeignKey('disponibilidad.id'), nullable=False) 
    duracion_horas = Column(Integer)
    activo = Column(Boolean, default=True)
    creado_en = Column(DateTime, default=datetime)
    actualizado_en = Column(DateTime, default=datetime, onupdate=datetime)
