"""Cliente TCP independiente: registrar, consultar o simular error de conexión."""
import argparse
from simos.distributed import request

if __name__=='__main__':
    p=argparse.ArgumentParser(description='Cliente SimOS')
    p.add_argument('action',choices=['registrar','consultar'])
    p.add_argument('--nombre',default='P6')
    p.add_argument('--llegada',type=int,default=0)
    p.add_argument('--rafaga',type=int,default=4)
    p.add_argument('--host',default='127.0.0.1')
    p.add_argument('--port',type=int,default=5050)
    a=p.parse_args()
    msg={'type':'list'} if a.action=='consultar' else {'type':'register','name':a.nombre,
           'arrival':a.llegada,'burst':a.rafaga}
    print(request(msg,a.host,a.port))
