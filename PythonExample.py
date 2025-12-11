import threading
from dobot_api import DobotApiDashboard, DobotApi, DobotApiMove, MyType
from time import sleep
import numpy as np

PARAMS=0
def connect_robot():
    try:
        ip = "192.168.1.6"
        dashboard_p = 29999
        move_p = 30003
        feed_p = 30004
        print("Estableciendo conexión...")
        dashboard = DobotApiDashboard(ip, dashboard_p)
        move = DobotApiMove(ip, move_p)
        feed = DobotApi(ip, feed_p)
        print(">.<¡Conexión exitosa!>!<")
        return dashboard, move, feed
    except Exception as e:
        print(":( Conexión fallida :(")
        raise e

if __name__ == '__main__':
    dashboard, move, feed = connect_robot()
   
    """
    ************************************
    ************************************
        if PARAMS  Compilación condicional: si el comando tiene argumentos
            0  El comando no tiene argumentos
            1  El comando tiene argumentos
            
        Incluye ejemplos de los siguientes comandos:
            EnableRobot
            DisableRobot
            DO
            AccJ
            SetArmOrientation
            RunScript
            PositiveSolution
            InverseSolution
            ModbusCreate
            GetHoldRegs
            DOGroup
            MovL
            MovLIO
            MoveJog
            Circle
    """
    
    """
    ************************************
    ************************************
     * Comando: EnableRobot
     * Función: Habilitar el robot (Servo On)
    """
    if PARAMS:
      dashboard.EnableRobot()    # Sin argumentos
    else:
       load=0.1
       centerX=0.1
       centerY=0.1
       centerZ=0.1
       dashboard.EnableRobot(load)    # 1 argumento
       
       dashboard.EnableRobot(load, centerX, centerY, centerZ)    # 4 argumentos
  
    """
    ************************************
    ************************************
     * Comando: DisableRobot
     * Función: Deshabilitar el robot (Servo Off)
    """
    dashboard.DisableRobot()    # Sin argumentos
     
     
    """
    ************************************
    ************************************
     * Comando: DO
     * Función: Establecer estado del puerto de salida digital (Instrucción en cola)
    """
    index=1
    status=1
    dashboard.DO(index,status)  
     
     
    """
     *******************************
     *******************************
     * Comando: AccJ
     * Función: Establecer relación de aceleración articular. Válido solo para comandos MovJ, MovJIO, MovJR, JointMovJ
    """
    index=1
    dashboard.AccJ(index)  
     
     
    """
     ******************************
     ******************************
     * Comando: SetArmOrientation
     * Función: Establecer orientación del brazo (sistema de mano)
    """
    if PARAMS:
        LorR=1
        dashboard.SetArmOrientation(LorR)    # 1 argumento
    else:
        LorR=1
        UorD=1
        ForN=1
        Config=1
        dashboard.SetArmOrientation(LorR, UorD, ForN, Config)    # 4 argumentos
    
    
    """
    ************************************
    ************************************
     * Comando: RunScript
     * Función: Ejecutar script Lua
    """
    name="luaname"
    dashboard.RunScript(name)  
     
    """
    ************************************
    ************************************
     * Comando: PositiveSolution
     * Función: Cinemática directa (Solución Positiva). (Calcula la posición espacial del efector final dados los ángulos de cada articulación)
    """
    J1=0.1
    J2=0.1
    J3=0.1
    J4=0.1
    User=1
    Tool=1
    dashboard.PositiveSolution(J1, J2, J3, J4,User, Tool)    # 1 argumento

     
    """
    ************************************
    ************************************
     * Comando: InverseSolution
     * Función: Cinemática inversa (Solución Inversa). (Calcula los ángulos de cada articulación dada la posición y postura del efector final)
    """  
    if PARAMS:
        J1=0.1
        J2=0.1
        J3=0.1
        J4=0.1
        User=1
        Tool=1
        dashboard.InverseSolution(J1, J2, J3, J4,User, Tool)    # 1 argumento
    else:
        J1=0.1
        J2=0.1
        J3=0.1
        J4=0.1
        User=1
        Tool=1
        isJointNear=1
        JointNear="JointNear"
        dashboard.InverseSolution(J1, J2, J3, J4,User, Tool,isJointNear, JointNear)  
        
    """
    ************************************
    ************************************
     * Comando: ModbusCreate
     * Función: Crear maestro Modbus
    """
    if PARAMS:
        ip="192.168.1.6"
        port=29999
        slave_id=1
        dashboard.ModbusCreate(ip, port, slave_id)    # 3 argumentos
    else:
        ip="192.168.1.6"
        port=29999
        slave_id=1
        isRTU=1
        dashboard.ModbusCreate(ip, port, slave_id, isRTU)    # 4 argumentos
     
     
    """
    ************************************
    ************************************
     * Comando: GetHoldRegs
     * Función: Leer registros de retención (Holding Registers)
       """
    if PARAMS:
        index=1
        addr=1
        count=1
        dashboard.GetHoldRegs(index, addr, count)    # 3 argumentos
    else:
        index=1
        addr=1
        count=1
        valType="valType"
        dashboard.GetHoldRegs(index, addr, count, valType)    # 4 argumentos    
     
    """
    ************************************
    ************************************
     * Comando: DOGroup
     * Función: Establecer estado de grupo de puertos de salida (Soporta hasta 64 argumentos)
    """
    if PARAMS:
        index=1
        value=1
        dashboard.DOGroup(index, value)    # 2 argumentos
    else:
        index=1
        value=1
        index2=1
        value2=1
        index32=1
        value32=1
        dashboard.DOGroup(index, value, index2, value2, index32, value32)    # 64 parámetros (parámetros omitidos)
     
     
    """
    ************************************
    ************************************
     * Comando: MovL
     * Función: Movimiento punto a punto (interpolación lineal), punto objetivo en coordenadas cartesianas
    """
    if PARAMS:
        x=1.0
        y=1.0
        z=1.0
        r=1.0
        move.MovL(x, y, z, r)    # Sin argumentos opcionales
    else:
        x=1.0
        y=1.0
        z=1.0
        r=1.0
        userparam="User=1"
        toolparam="Tool=1"
        speedlparam="SpeedL=1"
        acclparam="AccL=1"
        cpparam="CP=1" 
        move.MovL(x, y, z, r,userparam)    # user configurado. El orden de los argumentos opcionales es intercambiable
        move.MovL(x, y, z, r,userparam, toolparam)    # configurar user tool
        move.MovL(x, y, z, r,userparam, toolparam, speedlparam,)    # configurar user tool speedl
        move.MovL(x, y, z, r,userparam, toolparam, speedlparam, acclparam)    # configurar user tool speedl accl
        move.MovL(x, y, z, r,userparam, toolparam, speedlparam, acclparam, cpparam)    # configurar user tool speedl accl cp
     
     
    """
    ************************************
    ************************************
    * Comando: Arc
    * Función: Mover desde la posición actual usando interpolación circular hasta la posición objetivo en coordenadas cartesianas.
    Este comando debe combinarse con otros comandos de movimiento para determinar el punto de inicio del arco.
    """
    if PARAMS:
        x=1.0
        y=1.0
        z=1.0
        r=1.0
        x2=1.0
        y2=1.0
        z2=1.0
        r2=1.0
        move.Arc(x, y, z, r,x2, y2, z2, r2)    # Sin argumentos opcionales
    else:
        x=1.0
        y=1.0
        z=1.0
        r=1.0
        x2=1.0
        y2=1.0
        z2=1.0
        r2=1.0
        userparam="User=1"
        toolparam="Tool=1"
        speedlparam="SpeedL=1"
        acclparam="AccL=1"
        cpparam="CP=1" 
        move.Arc(x, y, z, r,x2, y2, z2, r2,cpparam,userparam,speedlparam, toolparam, speedlparam, acclparam)    # user tool El orden es intercambiable, no fijo
 
 
    """
    ************************************
    ************************************
     * Comando: MovLIO
     * Función: Establecer estado de puerto de salida digital en paralelo durante movimiento lineal. Punto objetivo en coordenadas cartesianas.
    """
    if PARAMS:
        x=1.0
        y=1.0
        z=1.0
        r=1.0
        Mode=1
        Distance=1
        Index=1
        Status=1
        move.MovLIO(x, y, z, r, Mode, Distance, Index, Status)    # Sin argumentos opcionales
    else:
        x=1.0
        y=1.0
        z=1.0
        r=1.0
        Mode=1
        Distance=1
        Index=1
        Status=1
        userparam="User=1"
        toolparam="Tool=1"
        speedlparam="SpeedL=1"
        acclparam="AccL=1"
        cpparam="CP=1" 
        move.MovLIO(x, y, z, r,Mode, Distance, Index, Status,cpparam,userparam,speedlparam, toolparam, speedlparam, acclparam)    # user tool El orden es intercambiable, no fijo    
     
    """
    ************************************
    ************************************
     * Comando: MoveJog
     * Función: Movimiento Jog, movimiento de distancia indefinida (Inching)
    """
    if PARAMS:
        axisID=""
        move.MoveJog(axisID)           
    else:
        axisID="j1+"
        CoordType="CoordType=0"
        userparam="User=0"
        toolparam="Tool=0"
        move.MoveJog(axisID, CoordType, userparam, toolparam)    

    ##    Enviar comando de parada MoveJog() para detener el movimiento del robot
    move.MoveJog()
    
    
    """
    ************************************
    ************************************
     * Comando: Circle
     * Función: Movimiento circular completo, válido solo para puntos en coordenadas cartesianas.
    """   
    if PARAMS:
        x=1.0
        y=1.0
        z=1.0
        r=1.0
        count=1
        move.Circle(x, y, z, r,count)           
    else:
        x=1.0
        y=1.0
        z=1.0
        r=1.0
        count=1
        userparam="User=0"
        toolparam="Tool=0"
        speedlparam="SpeedL=R"
        acclparam="AccL=R"
        move.Circle(x, y, z, r,count, userparam, toolparam, speedlparam, acclparam)