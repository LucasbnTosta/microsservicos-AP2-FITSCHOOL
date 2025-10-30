from models import db 
from sqlalchemy import Column, Integer, String, ForeignKey, VARCHAR, DATE, Float
from sqlalchemy.orm import relationship 
from datetime import date

class Atividades(db.Model):
    __tablename__ = "atividades"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    nome_atividade = Column(VARCHAR(100), nullable=False)
    descricao = Column(VARCHAR(100), nullable=False)
    peso_porcento = Column(Integer, ForeignKey("turma.id"), nullable=False)
    data_entrega = Column(DATE, nullable=False)
    professor_id = Column(Integer, ForeignKey("professor.id"), nullable=False)
    turma_id = Column(Integer, ForeignKey("turma.id"), nullable=False)
    
    turma = relationship("Turma", back_populates="alunos")
    professor = relationship("Professor", back_populates="turmas")
    def __repr__(self):
        return f'<Atividade {self.nome}>'
    
    
    
    def to_dict(self):
        return {
            'id': self.id,
            'nome_atividade': self.nome_atividade,
            'descricao': self.descricao,
            'peso_porcento': self.peso_porcento,
            'data_entrega': self.data_entrega.isoformat() if self.data_entrega else None,
            'professor': self.professor.to_dict() if self.professor else None,
            'turma': self.turma.to_dict() if self.turma else None
        }