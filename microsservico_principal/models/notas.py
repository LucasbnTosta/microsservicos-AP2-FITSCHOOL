from models import db 
from sqlalchemy import Column, Integer, String, ForeignKey, VARCHAR, DATE, Float
from sqlalchemy.orm import relationship 
from datetime import date

class Notas(db.Model):
    __tablename__ = "Notas"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    nota =Column(Float, nullable=False)
    aluno_id = Column(Integer, ForeignKey("aluno.id"), nullable=False)
    atividade_id = Column(Integer, ForeignKey("atividade.id"), nullable=False)
    
    aluno = relationship("Aluno", back_populates="notas")
    atividade = relationship("Atividades", back_populates="notas")
    def __repr__(self):
        return f'<Notas {self.nota}>'
    
    
    
    def to_dict(self):
        return {
            'id': self.id,
            'nota': self.nota,
            'aluno': self.aluno.to_dict() if self.aluno else None,
            'atividade': self.atividade.to_dict() if self.atividade else None
        }