#SEND AUTOMATIC EMAIL
from email.message import EmailMessage
import smtplib


def Send_email(sender, adressee, message, Subject):
    try:
        email = EmailMessage()
        email["From"] = sender
        email["To"] = adressee
        email["Subject"] = Subject
        email.set_content(message)
        smtp = smtplib.SMTP_SSL("smtp.gmail.com")
        smtp.login(sender, "yvurtdzdijyueuml")
        smtp.sendmail(sender, adressee, email.as_string())
        smtp.quit()
        state = True
    except Exception as Err:
        state = False
        print("Imposible enviar")
        print (Err)
    return state


def Hour_min_sec (SecToConvert):
    MinutesGet, SecondsGet = divmod(SecToConvert, 60)
    HoursGet, MinutesGet = divmod(MinutesGet, 60)
    return (HoursGet, MinutesGet, SecondsGet)

def Make_string(hour, minutes, seconds, Day, Month, Year):
    string_to_send = 'Este es un mensaje automatico enviado desde la Raspberry PI 3B+\nFecha del reporte %s-%s-%s\nLa Mega linéa estuvo frenada un total de: %s horas, %s minutos, %s segundos. ' % (Day,Month,Year,hour, minutes, seconds)
    return string_to_send
