"""Guarda las pruebas obligatorias (salida reproducible) en docs/evidencias.txt."""
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
from simos import cpu, memory, disk, concurrency, io_sim, distributed
from simos.security import SecurityManager

lines=[]
def put(*parts): lines.extend(str(part) for part in parts)

put('PROYECTO SIMOS - EVIDENCIAS CON DATOS OBLIGATORIOS',
    'Algoritmos implementados manualmente en Python 3; resultados reproducibles.','')
put('=== MODULO 1: CPU ===')
a=cpu.fcfs(cpu.DEFAULT_PROCESSES)
b=cpu.round_robin(cpu.DEFAULT_PROCESSES,3)
c=cpu.sjf_non_preemptive(cpu.DEFAULT_PROCESSES)
for r in [a,b,c]:put(cpu.format_cpu(r))
put(f'Comparación obligatoria: FCFS espera={a.average_wait:.2f}, RR={b.average_wait:.2f}. Mejor: FCFS.')
put('\n=== MODULO 2: CONCURRENCIA ===')
a=concurrency.run_counter(10,1000,False)
b=concurrency.run_counter(10,1000,True)
put(f'10 hilos x 1000: sin lock={a["actual"]} (valor variable por ejecución); con lock={b["actual"]}.')
c=concurrency.producer_consumer(5,20)
put(*c['events'])
put(f'Buffer=5; producidos={c["produced"]}; consumidos={len(c["consumed"])}; integridad={c["complete"]}.')
put('\n=== MODULO 3: MEMORIA ===')
for size in (3,4):
 for algo in ('FIFO','LRU','OPT'):
  result=memory.simulate(memory.DEFAULT_REFERENCES,size,algo)
  put(memory.format_memory(result))
put('\n=== MODULO 4: ALMACENAMIENTO ===')
for r in [disk.fcfs(70,disk.DEFAULT_REQUESTS),disk.sstf(70,disk.DEFAULT_REQUESTS),
          disk.scan(70,disk.DEFAULT_REQUESTS),disk.cscan(70,disk.DEFAULT_REQUESTS)]:
 put(disk.format_disk(r))
put('\n=== MODULO 5: SEGURIDAD ===')
with TemporaryDirectory() as temp:
 sec=SecurityManager(temp)
 user=sec.login('ana','ana123')
 authorized=sec.allowed(user,5)
 put('Rol Usuario intenta entrar al módulo 5: '+('PERMITIDA' if authorized else 'DENEGADA'))
 put(*sec.audit_tail())
put('\n=== MODULO 6: ENTRADA / SALIDA ===')
put(io_sim.format_print(io_sim.print_spool(io_sim.DEFAULT_JOBS)))
put('\n=== MODULO 7: CLIENTE / SERVIDOR ===')
with distributed.create_server('127.0.0.1',0) as server:
 t=Thread(target=server.serve_forever,daemon=True)
 t.start()
 port=server.server_address[1]
 put('Registrar: '+str(distributed.request({'type':'register','name':'P6','arrival':0,'burst':4},port=port)))
 put('Consultar: '+str(distributed.request({'type':'list'},port=port)))
 server.shutdown();t.join()
put('Servidor detenido: '+str(distributed.request({'type':'list'},port=port,timeout=0.5)))
path=Path(__file__).resolve().parent/'docs'/'evidencias.txt'
path.parent.mkdir(exist_ok=True)
path.write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(f'Evidencias guardadas en: {path}')
