#!/usr/bin/env python3

""" Read 10 holding registers and print result on stdout. """

import time
from pyModbusTCP.client import ModbusClient
from influxdb import InfluxDBClient

# init modbus client
#
#c = ModbusClient(debug=False, auto_open=True)
c = ModbusClient(host='localhost', port=502, auto_open=True, debug=False)

# Connect to database
dbclient = InfluxDBClient (host = 'localhost', port =8086, database ='monitoring' )
# main read loop
while True:
    try:
        # read 10 registers at address 0, store result in regs list
        # Modiied to rear 5 registers
        regs_l = c.read_holding_registers(0, 5)
        reg_0 = regs_l[0]
        reg_1=  regs_l[1]
        reg_2 = regs_l[2]
        reg_3 = regs_l[3]
        reg_4 = regs_l[4]
        
        # if success display registers
        if regs_l:
            #print('reg ad #0 to : %s' % regs_l)
            print('reg ad #0 to', len(regs_l), ': %s' % regs_l)
        else:
            print('unable to read registers')

        # Write to database
        json_body = [
            {
                "measurement" : "sample_measurement",
                "fields":{
                    "reg_0":reg_0,
                    "reg_1":reg_1,
                    "reg_2":reg_2,
                    "reg_3":reg_3,
                    "reg_4":reg_4
                }
            }
        ]

        print("Write point: {0}", format(json_body))
        dbclient.write_points(json_body)

        # sleep 2s before next polling

        
        time.sleep(2)
    except KeyboardInterrupt:
    #Disconect
        dbclient.close()
        break

    except Exception as e:
        print(e)