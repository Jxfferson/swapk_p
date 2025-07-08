from db import Base
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text, Boolean, Enum as SqlEnum
from enum import Enum
class Rol_Usuario(str, Enum):
    Administrador = "Administrador"
    Usuario = "Usuario"
    Auditor = "Auditor"
    Moderador = "Moderador"
    Verificado = "Verificado"
class Usuario(Base):
        __tablename__ = 'usuarios'
        id = Column(Integer, primary_key=True)
        nombre = Column(String(100))
        correo = Column(String(120))
        contraseña = Column(String(255))
        foto_perfil = Column(String(255))
        ubicacion = Column(String(100))
        tipo_usuario = Column(String(50))
        fecha_registro = Column(DateTime)
        estado = Column(String(20))
        rol_usuario = Column(SqlEnum(Rol_Usuario), default=Rol_Usuario.Usuario)