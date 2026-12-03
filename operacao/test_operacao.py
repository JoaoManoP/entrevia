import os
import secrets
import tempfile
import unittest
from pathlib import Path
from fastapi.testclient import TestClient
import app as module


class Workflow(unittest.TestCase):
    def test_shared_work_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            module.DB = Path(tmp) / "test.db"
            module.initialize()
            password = secrets.token_hex(16)
            with module.database() as db:
                for login, team in [('ana','A'), ('bia','A'), ('caio','B')]:
                    salt = os.urandom(16)
                    db.execute("INSERT INTO users VALUES(?,?,?,?)",
                               (login, team, salt, module.digest(password, salt)))
            with TestClient(module.app) as api:
                self.assertEqual(api.get('/api/fila').status_code, 401)
                api.auth = ('ana',password)
                data = dict(client='Oficina',title='Instalação',owner='bia',status='Aberta',
                            next_step='Agendar',request_id=secrets.token_hex(16))
                headers = {'X-Entrevia':'operacao'}
                self.assertEqual(api.get('/').status_code,200)
                self.assertEqual(api.post('/api/ordens',json=data).status_code,422)
                for _ in range(2):
                    self.assertEqual(api.post('/api/ordens',json=data,headers=headers).json(),{'id':1})
                api.auth = ('bia',password)
                orders = api.get('/api/fila').json()['orders']
                self.assertEqual(len(orders),1)
                change = dict(owner='bia',status='Concluída',next_step='Entregue',version=1)
                for expected in (200,409):
                    self.assertEqual(api.put('/api/ordens/1',json=change,headers=headers).status_code,expected)
                history = api.get('/api/ordens/1/historico').json()
                self.assertEqual([e['actor'] for e in history],['bia','ana'])
                api.auth = ('caio',password)
                self.assertEqual(api.get('/api/fila').json()['orders'],[])
                self.assertEqual(api.get('/api/ordens/1/historico').status_code,404)
                change['owner']='caio'
                self.assertEqual(api.put('/api/ordens/1',json=change,headers=headers).status_code,404)
