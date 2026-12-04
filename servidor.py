"""Arranque independiente del servidor del módulo 7."""
import argparse
from simos.distributed import create_server

if __name__=='__main__':
    parser=argparse.ArgumentParser(description='Servidor TCP de SimOS')
    parser.add_argument('--host',default='127.0.0.1')
    parser.add_argument('--port',type=int,default=5050)
    args=parser.parse_args()
    with create_server(args.host,args.port) as server:
        print(f'Servidor SimOS en {args.host}:{args.port}. Ctrl+C para terminar.',flush=True)
        try:server.serve_forever(poll_interval=0.1)
        except KeyboardInterrupt:print('\nServidor detenido.')
