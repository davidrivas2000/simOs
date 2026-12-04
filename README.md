SimOS v1.0 — simulador de sistema operativo

Proyecto de Sistemas Operativos en Python 3.10 o superior. Se implementan los siete módulos del enunciado y tres mejoras: SJF, OPT y C-SCAN. Es una simulación educativa: no modifica los procesos, la memoria ni el disco real del computador.

1. Instalación en Windows 11

1. Instala Python 3.10+ desde https://www.python.org/downloads/ y, si el instalador lo ofrece, marca Add Python to PATH.
2. Descomprime SimOS_Proyecto_Final.zip en una carpeta, por ejemplo Documentos\SimOS_Proyecto_Final.
3. Abre la carpeta en Visual Studio Code o en el Explorador de archivos.
4. En la barra de direcciones de la carpeta escribe powershell y presiona ENTER.
5. Comprueba Python con py --version (o python --version).
6. Ejecuta py main.py (o python main.py). No se instalan paquetes: se utiliza exclusivamente la biblioteca estándar.

Atajo: en Windows también puedes dar doble clic a Ejecutar_SimOS.bat. Para las otras acciones usa Iniciar_Servidor_TCP.bat y Verificar_Pruebas.bat. Si Windows pregunta, elige la ejecución normal solo después de revisar el código fuente.

Si aparece «Python no se reconoce», reabre PowerShell después de instalar Python, usa el comando py, o reinstala activando PATH.

2. Inicio de sesión (usuarios de demostración)

Usuario	Contraseña de prueba	Rol	Módulo 5
admin	admin123	Administrador	Permitido
ana	ana123	Usuario	Denegado
luis	luis123	Usuario	Denegado

La contraseña no se muestra al escribir. La primera ejecución crea datos/usuarios.json con sal y derivación de claves PBKDF2-HMAC-SHA256 y un archivo datos/bitacora.txt. Las cuentas se bloquean en la sesión actual tras tres intentos fallidos. Estas credenciales son solo para demostración educativa: no utilizar el simulador como mecanismo de autenticación real en producción.

3. Menú y qué hace cada opción

• 1. CPU: 5 procesos por defecto; FCFS, Round Robin (quantum configurable) y SJF. Imprime Gantt, tiempos de finalización, retorno y espera, compara medias. Fórmulas: retorno = fin - llegada; espera = retorno - ráfaga.
• 2. Concurrencia: 10 hilos × 1000 incrementos, con/sin mutex. El ensayo sin mutex introduce una pausa sleep(0) entre lectura/escritura para demostrar la carrera; el resultado puede variar según la ejecución. Productor-consumidor: cola sincronizada de 5 posiciones, 20 elementos, 2 productores y 2 consumidores.
• 3. Memoria: sustitución de páginas FIFO, LRU y OPT con 3/4 marcos o datos propios. Muestra cada referencia, marcos, aciertos y fallos.
• 4. Disco: FCFS, SSTF, SCAN (hasta el extremo antes de invertir el sentido si faltan solicitudes del otro lado) y C-SCAN. Muestra orden, recorrido y desplazamiento total. Convención SCAN explícita para evitar interpretaciones ambiguas.
• 5. Seguridad: solo admin: matriz de permisos, usuarios y eventos permitidos/denegados. Prueba denegación con ana intentando opción 5; después entra con admin para observar bitácora.
• 6. E/S: tres trabajos de impresión de duración 4, 2 y 3; los procesos pasan a Bloqueado mientras esperan la impresión y regresan a Listo cuando termina. Cola FIFO, salida de eventos y tiempos de espera.
• 7. Distribuido: registro y consulta de procesos mediante dos mensajes JSON/TCP; manejo visible del error cuando no existe servidor.
• 0. Salir: cierra la sesión y registra el evento.

4. Cómo demostrar cliente/servidor (módulo 7)

PowerShell 1, terminal del servidor:

py servidor.py

Verás Servidor SimOS en 127.0.0.1:5050. Déjalo abierto.

PowerShell 2, terminal del cliente:

py cliente.py registrar --nombre P6 --llegada 0 --rafaga 4
py cliente.py consultar

También puedes entrar en py main.py → usuario admin → opción 7 → registrar/consultar. Para demostrar tolerancia a fallos, cierra el servidor con Ctrl+C y repite py cliente.py consultar. Verás un error explicativo, pero el cliente no colapsa.

Si el puerto 5050 ya está ocupado, cambia ambos lados a --port 5051 (en el menú 7 escribe 5051). Para dos computadores de la misma red usa --host 0.0.0.0 en el servidor y la IP privada del equipo servidor en el cliente, solo en una red de confianza: el protocolo de práctica no cifra ni autentica los mensajes.

5. Casos de prueba del enunciado

Prueba	Entrada	Resultado de referencia
CPU FCFS	P1(0,8),P2(1,4),P3(2,9),P4(3,5),P5(6,2)	espera media 11.00
CPU RR	los mismos procesos, quantum 3	espera media 14.20
CPU SJF (extra)	los mismos procesos	espera media 7.80
Mutex	10 hilos × 1000	resultado sincronizado 10000
Productor-consumidor	buffer 5, 20 elementos	20 elementos consumidos exactamente una vez
Memoria (3)	cadena de 20 referencias	FIFO 15, LRU 12, OPT 9 fallos
Memoria (4)	misma cadena	FIFO 10, LRU 8, OPT 8 fallos
Disco	0..199, cabezal 70, subiendo; cola obligatoria	FCFS 825, SSTF 290, SCAN 318, C-SCAN 373
Seguridad	ana abre módulo 5	DENEGADA en bitácora
Impresora	tres trabajos: 4, 2 y 3; llegadas 0,0,1	esperas 0,4,5, promedio 3.00
Distribuido	registrar, consultar, apagar servidor	respuesta correcta y error manejado

Para generar la evidencia de texto de todas las pruebas:

py generar_evidencias.py

Se creará/actualizará docs/evidencias.txt. El contador sin mutex y el orden de mensajes concurrentes pueden variar por ejecución.

Para ejecutar las pruebas automatizadas:

py -m unittest discover -s tests -v

6. Estructura y explicación de archivos

SimOS_Proyecto_Final/
├── main.py                    # punto de entrada, inicia el menú
├── servidor.py                # servidor TCP de procesos
├── cliente.py                 # cliente TCP independiente
├── generar_evidencias.py      # ejecuta pruebas del PDF y guarda resultados
├── simos/
│   ├── cli.py                 # lectura de opciones + control de acceso
│   ├── cpu.py                 # FCFS, Round Robin y SJF
│   ├── concurrency.py         # hilos, mutex y cola sincronizada
│   ├── memory.py              # FIFO, LRU, OPT
│   ├── disk.py                # FCFS, SSTF, SCAN, C-SCAN
│   ├── security.py            # login, roles, hashes y bitácora
│   ├── io_sim.py              # impresora compartida
│   └── distributed.py         # sockets TCP + mensajes JSON
├── tests/test_simos.py        # tests automatizados
├── docs/                      # guía, evidencia y presentación
└── datos/                     # se genera al iniciar; usuarios y auditoría

7. Guía para la sustentación

Lee docs/GUIA_PARA_SUSTENTAR.md y utiliza docs/Presentacion_SimOS.pptx (máximo 8 diapositivas). El informe PDF está en docs/Informe_Tecnico_SimOS.pdf; completa los nombres reales, fecha, capturas verificadas y actividades realizadas por cada integrante antes de entregar.

El docente puede cambiar quantum, cantidad de marcos o posición inicial del cabezal. Los menús preguntan estos valores en tiempo real. Antes de sustentar: ejecutar pruebas, sacar capturas y mostrar datos/bitacora.txt al probar permisos.

8. Declaración sobre el apoyo de IA

El enunciado permite usar IA como apoyo si se declara y se explica su uso. Una declaración que el equipo puede adaptar y respaldar con su trabajo real:

Se empleó ChatGPT como apoyo para organizar la estructura inicial de SimOS, explicar algoritmos, generar una implementación de referencia y diseñar pruebas. El grupo revisó, ejecutó, verificó y adaptó el código; cada estudiante debe poder explicar y modificar los módulos que presenta.

No atribuyan al grupo pruebas, correcciones o modificaciones que no hayan realizado. Antes de entrega, revisen la solución juntos y registren aportes propios y commits reales en Git.