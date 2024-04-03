#This is to test Email.py
from Email_V1 import Hour_min_sec
from Email_V1 import Make_string
from Email_V1 import Send_email
from datetime import datetime
from Writer_csv import Write_csv
from Reader_csv import Read_csv


#Date to be write
My_header = ['Adresse']
My_data = [['maximiliano.alcaraz@newsan.com.ar'],['maximilianoalcaraz2@gmail.com']]
Write_csv(My_header, My_data)

#Read CSV
My_header_read, My_data_read = Read_csv(file_name='email_data.csv')
print(My_header_read)
print(My_data_read)
type(My_data_read)

#Teste send email

#Testeo de Hour_min_sec
Segundos_test = 14656
(H, M, S) = Hour_min_sec(Segundos_test)
print('Horas: %s, Minutos: %s, Segundos: %s'% (H,M,S))

#Testeto de Make_string
Fecha_actual = datetime.now()
Day = Fecha_actual.day
Month = Fecha_actual.month
Year = Fecha_actual.year

Mensajeli = Make_string(H, M, S,Day, Month,Year)
print(Mensajeli)

#Testeo del envio automatico del mail.
Envio_state = False
Intentos = 0
CANTIDAD_INTENTOS = 3
Asunteli = "Mensaje Automático"
Hora_envio = 11
Minutos_envio = 23
Sender = "maximilianoalcaraz85@gmail.com"
#Send_email ( Sender, Adressee, Mensajeli, Asunteli)

while(True):
    Fecha_actual = datetime.now()
    if(Fecha_actual.hour == Hora_envio and Fecha_actual.minute == Minutos_envio and Envio_state == False and Intentos < CANTIDAD_INTENTOS):
        Envio_state = Send_email ( Sender, My_data_read, Mensajeli, Asunteli)
        print('Intento %i'% Intentos)
        if( Envio_state == False):
            Intentos+=1
        else:
            print("Fue enviado")
            break
    else:
        print("No fue enviado")
        break