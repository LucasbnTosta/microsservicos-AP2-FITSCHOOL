from flask import request, jsonify
from models import db
from models.atividade import Atividades
from flasgger import swag_from

class AtividadesController:

    @staticmethod
    @swag_from({
        'tags': ['Atividades'],
        'summary': 'listar todas as atividades',
        "responses": {
            '200': {
                'description': 'Lista de atividades retornada com sucesso',
                'content': {
                    'application/json': {
                        'example': [
                            {
                                'id': 1,
                                'nome_atividade': "atividade de matematica",
                                'descricao': 'teste de descricao',
                                'peso_porcento': 20,
                                'data_entrega': '2009-03-10',
                                'professor': 1,
                                'turma': 1 
                            }
                        ]
                    }
                }
            }
        }
    })
    def listar_atividades():
        atividades = Atividades.query.all()
        atividades_list = [atividade.to_dict() for atividade in atividades]
        return jsonify(atividades_list), 200
    
    @staticmethod
    @swag_from({
        'tags': ['Atividades'],
        'summary': 'Criar uma nova atividade',
        "requestBody": {
            "required": True,
            "content": {
                "application/json": {
                    "schema": {
                        "type": "object",
                        "properties": {
                            "nome_atividade": {"type": "string"},
                            "descricao": {"type": "string"},
                            "peso_porcento": {"type": "integer"},
                            "data_entrega": {"type": "string", "format": "date"},
                            "professor_id": {"type": "integer"},
                            "turma_id": {"type": "integer"}
                        },
                        "required": ["nome_atividade", "descricao", "peso_porcento", "data_entrega", "professor_id", "turma_id"]
                    }
                }
            }
        },
        "responses": {
            '201': {
                'description': 'Atividade criada com sucesso',
                'content': {
                    'application/json': {
                        'example': {
                            'id': 1,
                            'nome_atividade': "atividade de matematica",
                            'descricao': 'teste de descricao',
                            'peso_porcento': 20,
                            'data_entrega': '2009-03-10',
                            'professor': 1,
                            'turma': 1 
                        }
                    }
                }
            }
        }
    })
    def criar_aluno():
        data = request.get_json()
        nova_atividade = Atividades(
            nome_atividade=data['nome_atividade'],
            descricao=data['descricao'],
            peso_porcento=data['peso_porcento'],
            data_entrega=data['data_entrega'],
            professor_id=data['professor_id'],
            turma_id=data['turma_id']
        )
        db.session.add(nova_atividade)
        db.session.commit()
        return jsonify(nova_atividade.to_dict()), 201
    
    @staticmethod
    @swag_from({
        'tags': ['Atividades'],
        'summary': 'Buscar atividade por ID',
        "parameters": [
            {
                "name": "atividade_id",
                "in": "path",
                "required": True,
                "schema": {"type": "integer"},
                "description": "ID da atividade a ser buscada"
            }
        ],  
          'responses': {
            '200': {'description': 'Aluno encontrado'},
            '404': {'description': 'Aluno não encontrado'}
        }
    })
    def buscar_atividade_por_id(atividade_id):
        atividade = Atividades.query.get(atividade_id)
        if atividade:
            return jsonify(atividade.to_dict()), 200
        else:
            return jsonify({'message': 'Atividade não encontrada'}), 404    
    