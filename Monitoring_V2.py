#Monitoring

from pickle import TRUE
import RPi.GPIO as GPIO
import time
#Define inputs
GPIO05 = 5
GPIO06 = 6
GPIO09 = 9
GPIO10 =10
GPIO11 = 11
GPIO13 = 13
GPIO14 = 14
GPIO15 = 15
GPIO17 = 17
GPIO19 = 19
GPIO22 = 22
GPIO26 = 26
GPIO27 = 27
#Setings
GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)          #Using number after GPIO title
GPIO.setup(GPIO05 , GPIO.IN)   
GPIO.setup(GPIO06 , GPIO.IN)
GPIO.setup(GPIO09 , GPIO.IN)
GPIO.setup(GPIO10 , GPIO.IN)
GPIO.setup(GPIO11 , GPIO.IN)
GPIO.setup(GPIO13 , GPIO.IN)
GPIO.setup(GPIO14 , GPIO.IN)
GPIO.setup(GPIO15 , GPIO.IN)
GPIO.setup(GPIO17 , GPIO.IN)
GPIO.setup(GPIO19 , GPIO.IN)
GPIO.setup(GPIO22 , GPIO.IN)
GPIO.setup(GPIO26 , GPIO.IN)
GPIO.setup(GPIO27 , GPIO.IN)

#PEM_1
init_count_1= False
start_1 = 0
last = 0

#PEM_2
init_count_2= False
start_2 = 0
last_2 = 0

#PEM3
init_count_3 = False
start_3 = 0
last_3 = 0

#PEM4
init_count_4 = False
start_4 = 0
last_4 = 0

#PEM5
init_count_5 = False
start_5 = 0
last_5 = 0

#PEM6
init_count_6 = False
start_6 = 0
last_6 = 0

#PEM7
init_count_7 = False
start_7 = 0
last_7 = 0

#PEM8
init_count_8 = False
start_8 = 0
last_8 = 0

#PEM9
init_count_9 = False
start_9 = 0
last_9 = 0

#PEM10
init_count_10 = False
start_10 = 0
last_10 = 0

#PEM11
init_count_11 = False
start_11 = 0
last_11 = 0

#PEM12
init_count_12 = False
start_12 = 0
last_12 = 0

#PEM13
init_count_13 = False
start_13 = 0
last_13 = 0



#Total
init_count_tot = False
start_tot = 0
last_tot = 0
PEMs_state = False










#Function returns the omount of time the a specific GPIO was activated
def Monitoring_state_PEM_1(accum):
    global init_count_1, start_1, last
    
    if (init_count_1 == False and GPIO.input(GPIO17) == 0 ):
        start_1 = time.time()
        init_count_1 = True
        last = accum
        
    elif (init_count_1 == True and GPIO.input(GPIO17) == 0):
        accum= last + time.time() - start_1
        
    elif(init_count_1 == True and GPIO.input(GPIO17) == 1):
        init_count_1 = False
        last = accum
        
    else:
        accum = last     
    
    return accum
    

#Function returns the omount of time the a specific GPIO was activated
def Monitoring_state_PEM_2(accum):
    global init_count_2, start_2, last_2
    
    if (init_count_2 == False and GPIO.input(GPIO27) == 0 ):
        start_2 = time.time()
        init_count_2 = True
        last_2 = accum
        
    elif (init_count_2 == True and GPIO.input(GPIO27) == 0):
        accum= last_2 + time.time() - start_2
        
    elif(init_count_2 == True and GPIO.input(GPIO27) == 1):
        init_count_2 = False
        last_2 = accum
        
    else:
        accum = last_2    
    
    return accum



#Function returns the omount of time the a specific GPIO was activated


def Monitoring_state_PEM_3(accum):
    global init_count_3, start_3, last_3
   
    if (GPIO.input(GPIO22) == 0 and init_count_3 == False):
        start_3 = time.time()
        init_count_3 = True
        last_3 = accum
    elif (init_count_3 == True and GPIO.input(GPIO22) == 0):
        accum = last_3 + time.time() - start_3

    elif (init_count_3 == True and GPIO.input(GPIO22) == 1):
        init_count_3 = False
        last_3 = accum    
    else:
        accum = last_3
    
    return accum



#Function returns the amount of time the a specific GPIO was activated
def Monitoring_state_PEM_4(accum):
    global init_count_4, start_4, last_4
    
    if (GPIO.input(GPIO10) == 0 and init_count_4 == False ):
        start_4 = time.time()
        init_count_4 = True
        last_4 = accum
        
    elif(init_count_4 == True and GPIO.input(GPIO10) == 0):
        accum = last_4 + time.time() - start_4
        
    elif(init_count_4 == True and GPIO.input(GPIO10) == 1):
        init_count_4 = False
        last_4 = accum
    else:
        accum = last_4
    
    return accum




#Function returns the amount of time the a specific GPIO was activated

def Monitoring_state_PEM_5(accum):
    global init_count_5, start_5, last_5
    if (GPIO.input(GPIO09) == 0):
        accum = 17
    else:
        accum = 37 
    return accum


#Function returns the amount of time the a specific GPIO was activated
def Monitoring_state_PEM_6(accum):
    global init_count_6, start_6, last_6
    if(GPIO.input(GPIO11) == 0 and init_count_6 == False):
        start_6 = time.time()
        init_count_6 = True
        last_6 = accum
    
    elif(init_count_6 == True and GPIO.input(GPIO11) == 0):
        accum = last_6 + time.time() - start_6
    
    elif(init_count_6 == True and GPIO.input(GPIO11) == 1 ):
        init_count_6 = False
        last_6 = accum
    else:
        accum = last_6
    return accum

#Function returns the amount of time the a specific GPIO was activated
def Monitoring_state_PEM_7(accum):
    global init_count_7, start_7, last_7
    if(GPIO.input(GPIO05) == 0 and init_count_7 == False):
        start_7 = time.time()
        init_count_7 = True
        last_7 = accum
    
    elif(init_count_7 == True and GPIO.input(GPIO05) == 0):
        accum = last_7 + time.time() - start_7
    
    elif(init_count_7 == True and GPIO.input(GPIO05) == 1 ):
        init_count_7 = False
        last_7 = accum
    else:
        accum = last_7
    return accum

#Function returns the amount of time the a specific GPIO was activated
def Monitoring_state_PEM_8(accum):
    global init_count_8, start_8, last_8
    if(GPIO.input(GPIO06) == 0 and init_count_8 == False):
        start_8 = time.time()
        init_count_8 = True
        last_8 = accum
    
    elif(init_count_8 == True and GPIO.input(GPIO06) == 0):
        accum = last_8 + time.time() - start_8
    
    elif(init_count_8 == True and GPIO.input(GPIO06) == 1 ):
        init_count_8 = False
        last_8 = accum
    else:
        accum = last_8
    return accum


#Function returns the amount of time the a specific GPIO was activated
def Monitoring_state_PEM_9(accum):
    global init_count_9, start_9, last_9
    if(GPIO.input(GPIO13) == 0 and init_count_9 == False):
        start_9 = time.time()
        init_count_9 = True
        last_9 = accum
    
    elif(init_count_9 == True and GPIO.input(GPIO13) == 0):
        accum = last_9 + time.time() - start_9
    
    elif(init_count_9 == True and GPIO.input(GPIO13) == 1 ):
        init_count_9 = False
        last_9 = accum
    else:
        accum = last_9
    return accum

#Function returns the amount of time the a specific GPIO was activated
def Monitoring_state_PEM_10(accum):
    global init_count_10, start_10, last_10
    if(GPIO.input(GPIO19) == 0 and init_count_10 == False):
        start_10 = time.time()
        init_count_10 = True
        last_10 = accum
    
    elif(init_count_10 == True and GPIO.input(GPIO19) == 0):
        accum = last_10 + time.time() - start_10
    
    elif(init_count_10 == True and GPIO.input(GPIO19) == 1 ):
        init_count_10 = False
        last_10 = accum
    else:
        accum = last_10
    return accum

#Function returns the amount of time the a specific GPIO was activated
def Monitoring_state_PEM_11(accum):
    global init_count_11, start_11, last_11
    if(GPIO.input(GPIO26) == 0 and init_count_11 == False):
        start_11 = time.time()
        init_count_11 = True
        last_11 = accum
    
    elif(init_count_11 == True and GPIO.input(GPIO26) == 0):
        accum = last_11 + time.time() - start_11
    
    elif(init_count_11== True and GPIO.input(GPIO26) == 1 ):
        init_count_11 = False
        last_11 = accum
    else:
        accum = last_11
    return accum

#Function returns the amount of time the a specific GPIO was activated
def Monitoring_state_PEM_12(accum):
    global init_count_12, start_12, last_12
    if(GPIO.input(GPIO14) == 0 and init_count_12 == False):
        start_12 = time.time()
        init_count_12 = True
        last_12 = accum
    
    elif(init_count_12 == True and GPIO.input(GPIO14) == 0):
        accum = last_12 + time.time() - start_12
    
    elif(init_count_12== True and GPIO.input(GPIO14) == 1 ):
        init_count_12 = False
        last_12 = accum
    else:
        accum = last_12
    return accum

#Function returns the amount of time the a specific GPIO was activated
def Monitoring_state_PEM_13(accum):
    global init_count_13, start_13, last_13
    if(GPIO.input(GPIO15) == 0 and init_count_13 == False):
        start_13 = time.time()
        init_count_13 = True
        last_13 = accum
    
    elif(init_count_13 == True and GPIO.input(GPIO15) == 0):
        accum = last_13 + time.time() - start_13
    
    elif(init_count_13== True and GPIO.input(GPIO15) == 1 ):
        init_count_13 = False
        last_13 = accum
    else:
        accum = last_13
    return accum




def Monitoring_accum(accum):
    global init_count_tot, start_tot, last_tot, PEMs_state
    if(GPIO.input(GPIO17)== 0 or GPIO.input(GPIO27)== 0 or GPIO.input(GPIO22)== 0 or GPIO.input(GPIO10)== 0 or GPIO.input(GPIO09)== 0 or GPIO.input(GPIO11) == 0 or GPIO.input(GPIO05)==0 or GPIO.input(GPIO06)==0 or GPIO.input(GPIO13)==0 or GPIO.input(GPIO10)==0 or GPIO.input(GPIO26)==0 or GPIO.input(GPIO14)==0 or GPIO.input(GPIO15)==0):
        PEMs_state = True
    else :
        PEMs_state = False

    if(init_count_tot == False and PEMs_state == True):
        start_tot = time.time()
        init_count_tot = True
        last_tot = accum
    elif(init_count_tot == True and PEMs_state == True):
        accum = last_tot + time.time() - start_tot

    elif(init_count_tot == True and PEMs_state == False):
        init_count_tot = False
        last_tot = accum
    else:
        accum = last_tot
         
    return accum


        
        