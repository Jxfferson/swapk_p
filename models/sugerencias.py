from db import Base
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text, Boolean, Enum as SqlEnum
from enum import Enum
class Tipo_Sugerencia(str, Enum):
    Nueva_Categoria = "Nueva Categoria"
    Reporte_Error = "Reporte Error"
    Mejora_UIUX = "Mejora UI - UX"
    Mejora_Funcionalidad = "Mejora Funcionalidad"
    Sugerencia_General = "Sugerencia General" 
    Otro = "Otro"
    Peticion_Caracteristica = "Peticion Caracteristica"
class Sugerencia(Base):
        __tablename__ = 'sugerencias'
        id = Column(Integer, primary_key=True)
        usuario_id = Column(Integer, ForeignKey('usuarios.id'))
        mensaje = Column(Text)
        fecha = Column(DateTime)
        tipo = Column(SqlEnum(Tipo_Sugerencia), default=Tipo_Sugerencia.Otro)