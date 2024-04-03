#!/usr/bin/env python3

from influxdb import InfluxDBClient
import Monitoring_V2
import time

#Initialize variable
Refresh = 5
PEM_1=0
PEM_2=0
PEM_3=0
PEM_4=0
PEM_5=0
PEM_6=0
PEM_7=0
PEM_8=0
PEM_9=0
PEM_10=0
PEM_11=0
PEM_12=0
PEM_13=0
PEM_TOT=0


#Time now to initialice
t_actual = time.time()

#Influx DB Client declaration
dbclient = InfluxDBClient (host = 'localhost', port =8086, database ='monitoring' )


# main read loop
while True:
    try:

        # red the amount of time that a specified PEM was stoped
        PEM_1 = Monitoring_V2.Monitoring_state_PEM_1(PEM_1)
        PEM_2 = Monitoring_V2.Monitoring_state_PEM_2(PEM_2)
        PEM_3 = Monitoring_V2.Monitoring_state_PEM_3(PEM_3)
        PEM_4 = Monitoring_V2.Monitoring_state_PEM_4(PEM_4)
        PEM_5 = Monitoring_V2.Monitoring_state_PEM_5(PEM_5)
        PEM_6 = Monitoring_V2.Monitoring_state_PEM_6(PEM_6)
        PEM_7 = Monitoring_V2.Monitoring_state_PEM_7(PEM_7)
        PEM_8 = Monitoring_V2.Monitoring_state_PEM_8(PEM_8)
        PEM_9 = Monitoring_V2.Monitoring_state_PEM_9(PEM_9)
        PEM_10 = Monitoring_V2.Monitoring_state_PEM_10(PEM_10)
        PEM_11 = Monitoring_V2.Monitoring_state_PEM_11(PEM_11)
        PEM_12 = Monitoring_V2.Monitoring_state_PEM_12(PEM_12)
        PEM_13 = Monitoring_V2.Monitoring_state_PEM_13(PEM_13)
        PEM_TOT= Monitoring_V2.Monitoring_accum(PEM_TOT)


        # Write to database
        json_body = [
            {
                "measurement" : "dead_time",
                "fields":{
                    "PEM_1":int(PEM_1),
                    "PEM_2":int(PEM_2),
                    "PEM_3":int(PEM_3),
                    "PEM_4":int(PEM_4),
                    "PEM_5":int(PEM_5),
                    "PEM_6":int(PEM_6),
                    "PEM_7":int(PEM_7),
                    "PEM_8":int(PEM_8),
                    "PEM_9":int(PEM_9),
                    "PEM_10":int(PEM_10),
                    "PEM_11":int(PEM_11),
                    "PEM_12":int(PEM_12),
                    "PEM_13":int(PEM_13),
                    "PEM_TOT":int(PEM_TOT)
                }
            }
        ]

        #Unblocking time to send information
        if(time.time() - t_actual > Refresh ):
            t_actual = time.time()
            print("Write point: {0}", format(json_body))
            dbclient.write_points(json_body)


    except KeyboardInterrupt:
    #Disconect
        dbclient.close()
        break

    except Exception as e:
        print(e)