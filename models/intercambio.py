from db import Base
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text, Boolean, Enum as SqlEnum
from enum import Enum
class EstadoIntercambios(str, Enum):
    Propuesto = "Propuesto"
    Aceptado = "Aceptado"
    En_progreso = "En_progreso"
    Finalizado = "Finalizado"
    Cancelado = "Cancelado"
    Rechazado = "Rechazado"
    Expirado = "Expirado"
class Intercambio(Base):
        __tablename__ = 'intercambios'
        id = Column(Integer, primary_key=True)
        ofertante_id = Column(Integer, ForeignKey('usuarios.id'))
        receptor_id = Column(Integer, ForeignKey('usuarios.id'))
        habilidad_ofrecida_id = Column(Integer, ForeignKey('habilidades.id'))
        habilidad_buscada_id = Column(Integer, ForeignKey('habilidades.id'))
        fecha_inicio = Column(DateTime)
        fecha_cierre = Column(DateTime)
        estado = Column(SqlEnum(EstadoIntercambios), default=EstadoIntercambios.Propuesto)