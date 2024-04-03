Los archivos Sever y Clinfux funcinan para escribir y leer 5 registros del tipo respectivamente.
Server escribe la fecha y hora desde el momento que se ejecuta.
Clinfux consulta al server,escribe en pantalla el resultado, genera un Json con para subir en la base de datos de Influx, imprime en pantalla el Json, conecta con la base de datos usando la IP local y el puerto 8086 y periodicamente escribe los datos actualizados.

La direccion por default del Server (Modbus) es 0.0.0.0 y el puerto 502 por lo tanto el Cliente debe apuntar a esa direccion y puerto.

MODO DE EJECUCION EN WINDOWS
Abrir CMD en la carpeta de los archivos
Ejecutar python Server.py
Ejecutar python Clinfux.py

MODO DE EJECUCION EN LINUX
Abrir una terminal en el directorio que contiene los arcivos.
Ejecutar sudo python3 Server.py (importante darle permisos)
Ejecutar python3 Clinfux.py	(No es necesario dale permisos)
