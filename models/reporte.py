from db import Base
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text, Boolean, Enum as SqlEnum
from enum import Enum
class EstadoReportes(str, Enum):
    Pendiente = "Pendiente"
    En_Revision = "En_Revisiono"
    Resulto = "Resulto"
    Rechazado = "Rechazado"
    Escalado = "Escalado"
    Cerrado = "Cerrado"
class Reporte(Base):
        __tablename__ = 'reportes'
        id = Column(Integer, primary_key=True)
        reportado_id = Column(Integer, ForeignKey('usuarios.id'))
        reportador_id = Column(Integer, ForeignKey('usuarios.id'))
        motivo = Column(String(255))
        detalle = Column(Text)
        fecha = Column(DateTime)
        estado = Column(SqlEnum(EstadoReportes), default=EstadoReportes.Pendiente)