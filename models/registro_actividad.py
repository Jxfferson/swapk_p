from db import Base
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text, Boolean, Enum as SqlEnum
from enum import Enum
class Tipo_Actividad(str, Enum):
    Actualizar_Pefil = "Actualizar Pefil"
    Cambio_Contrasena = "Cambio Contrasena"
    Crear_Intercambio = "Crear Intercambio"
    Cancelar_Intercambio = "Cancelar Intercambio"
    Actualizar_Intecambio = "Actualizar Intecambio"
    Sugerencias = "Sugerencias"
    Dar_Feedback = "Dar Feedback"
    Cambio_Rol = "Cambio Rol"
    Bloqueo_Usuarios = "Bloqueo Usuarios"
class RegistroActividad(Base):
        __tablename__ = 'registro_actividad'
        id = Column(Integer, primary_key=True)
        usuario_id = Column(Integer, ForeignKey('usuarios.id'))
        accion = Column(SqlEnum(Tipo_Actividad), default=Tipo_Actividad.Actualizar_Pefil)
        fecha_hora = Column(DateTime)