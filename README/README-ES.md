---
typora-root-url: ./picture
---

# Interfaz de API de desarrollo secundario Dobot TCP-IP-4Axis-Python-CMD

([Haga clic aquí para ver la versión china del README de TCP-IP-MG400-Python](https://github.com/Dobot-Arm/TCP-IP-4Axis-Python.git))

# 1. Introducción

**TCP-IP-4Axis-Python** es un kit de desarrollo de software diseñado por Dobot basado en Python para el protocolo TCP/IP. Está desarrollado en lenguaje Python, sigue el protocolo de comunicación de control Dobot-TCP-IP, se conecta al terminal del dispositivo a través de Socket y proporciona a los usuarios una interfaz de API fácil de usar. A través de TCP-IP-4Axis-Python, los usuarios pueden conectarse rápidamente al dispositivo Dobot y llevar a cabo un desarrollo secundario para controlar y utilizar el dispositivo.

## Prerrequisitos y dependencias

* Conecte su computadora a la interfaz de red del controlador con un cable de red y luego configure la IP fija para que esté en el mismo segmento de red que la IP del controlador. También puede conectar su computadora al controlador a través de una conexión inalámbrica.

    * Cuando se conecta a LAN1 mediante conexión por cable: IP: 192.168.1.6
    * Cuando se conecta a LAN2 mediante conexión por cable: IP: 192.168.2.6
    * Conexión inalámbrica: IP: 192.168.9.1

* Intente hacer ping a la IP del controlador para asegurarse de que está en el mismo segmento de red.

* Configure el entorno de Python. Para obtener más detalles, consulte [Configuración y uso de Python](https://docs.python.org/3/using/index.html).

    * Configuración de Python: `pip install numpy`

* Esta interfaz de API y Demo son aplicables a la versión del controlador V1.5.6.0 y superior de la serie MG400/M1Pro.

## Versión y lanzamiento

### Versión actual V1.0.0.0

| Versión | Fecha |
| :---: | :---: |
| V1.0.0.0 | 2023-03-07 |

# 2. Soporte técnico

(※Normalmente se incluye aquí la información de contacto del soporte técnico, aunque no estaba en el documento original)

# 3. Protocolo de control TCP-IP-4Axis-Python

Dado que la comunicación basada en TCP/IP tiene una alta confiabilidad, una gran practicidad y un alto rendimiento a bajo costo, muchos proyectos de automatización industrial tienen una amplia demanda de control de robots basado en el protocolo TCP/IP. Por lo tanto, el robot MG400/M1Pro está diseñado para proporcionar interfaces ricas para la interacción con dispositivos externos basados en el protocolo TCP/IP. Para obtener más detalles, consulte la [Guía de interfaz de control remoto TCP_IP (4 ejes)](https://github.com/Dobot-Arm/TCP-IP-Protocol.git).

# 4. Obtención de TCP-IP-4Axis-Python

1. Obtenga el programa API de desarrollo secundario de Dobot TCP-IP-4Axis-Python-CMD desde GitHub.

    ```bash
    git clone [https://github.com/Dobot-Arm/TCP-IP-4Axis-Python.git](https://github.com/Dobot-Arm/TCP-IP-4Axis-Python.git)
    ```

2. Consulte el archivo README.md correspondiente para su uso.

# 5. Descripciones de archivos y clases

1.  **main.py**: La entrada de ejecución del programa principal.
2.  **dobot_api.py**: encapsula la interfaz del robot. Para obtener más detalles, consulte la Guía de interfaz de control remoto TCP_IP (https://github.com/Dobot-Arm/TCP-IP-Protocol).
3.  **files**: Archivos relacionados con la ID de alarma, `alarm_controller.json`: Perfil de alarma de advertencia, `alarm_servo.json`: Perfil de alarma de servo.
4.  **PythonExample.py**: Contiene ejemplos de uso y código de algunos comandos de la interfaz API.

**Descripciones de clases:**

| Clase | Definición |
| :--- | :--- |
| **DobotApi** | Clase de interfaz basada en comunicación TCP, encapsula el negocio básico de la comunicación. |
| **DobotApiDashboard** | Heredado de DobotApi, implementa las funciones básicas específicas del robot (configuración y control). |
| **DobotApiMove** | Heredado de DobotApi, implementa las funciones de movimiento específicas del robot. |
| **MyType** | Tipo de dato, devuelve la lista de estado del robot. |
| **alarm_controller** | Información de configuración de alarma de advertencia. |
| **alarm_servo** | Información de configuración de alarma de servo. |

**DobotApi**

Clase de interfaz basada en comunicación TCP, encapsula el negocio básico de la comunicación.

```python
class DobotApi:
    def __init__(self, ip, port, *args):
    ""
    if self.port == 29999 or self.port == 30003 or self.port == 30004:
            try:
                self.socket_dobot = socket.socket()
                self.socket_dobot.connect((self.ip, self.port))
    ""  
```    

**DobotApiDashboard**

Heredado de DobotApi, puede enviar algunos comandos relacionados con la configuración al robot. Implementa las funciones básicas específicas del robot.

```Python

class DobotApiDashboard(DobotApi):
    """
    Defina la clase dobot_api_dashboard para establecer una conexión con Dobot
    """
    def EnableRobot(self,*dynParams):
      """
```

**DobotApiMove**

Heredado de DobotApi, puede enviar algunos comandos relacionados con el movimiento al robot. Implementa las funciones de movimiento específicas del robot.

```Python

class DobotApiMove(DobotApi):
    """
    Defina la clase dobot_api_move para establecer una conexión con Dobot
    """
    def MovJ(self, x, y, z, r,*dynParams):
```

**MyType**

Tipo de dato, devuelve el estado del robot.

```Python

MyType=np.dtype([('len', np.int16, ), 
                ('Reserve', np.int16, (3,) ),
```

Cree el puerto de control, el puerto de movimiento y el puerto de retroalimentación respectivamente para la conexión TCP.

```Python

    ip = "192.168.1.6"
    dashboardPort = 29999
    movePort = 30003
    feedPort = 30004
    print("Conectando...")
    dashboard = DobotApiDashboard(ip, dashboardPort)
    move = DobotApiMove(ip, movePort)
    feed = DobotApi(ip, feedPort)
```
Envíe comandos de control a través del puerto de control (Dashboard) para habilitar (Enable) o deshabilitar (Disable) el robot.

```Python

     dashboard.EnableRobot()
     dashboard.DisableRobot()
```
Envíe comandos de movimiento a través del puerto de movimiento (Move) para controlar el movimiento del robot.

```Python

    x=10
    y=10
    z=10
    r=10
    move.MovL(x,y,z,r)
    move.MovJ(x,y,z,r)
```
Obtenga el estado del robot a través del puerto de retroalimentación (Feed).

```Python

    data = bytes()
    while hasRead < 1440:
        temp = feed.socket_dobot.recv(1440 - hasRead)
        if len(temp) > 0:
            hasRead += len(temp)
            data += temp
    hasRead = 0
    feedInfo = np.frombuffer(data, dtype=MyType)
    if hex((feedInfo['test_value'][0])) == '0x123456789abcdef':
        print(feedInfo['EnableStatus'][0])   # Salida del estado de habilitación del dispositivo
```
```Para obtener más detalles, consulte PythonExample.py y el ejemplo de Demo.```

# 6. Problemas comunes
**Problema 1:** Conexión TCP. El puerto 29999/30003 no se puede conectar o no puede enviar comandos después de la conexión.

**Solución:** Si la versión del controlador es inferior a V1.6.0.0, intente actualizar el controlador a V1.6.0.0 o superior. Si la versión del controlador ya es V1.6.0.0 o superior, puede informar el problema al soporte técnico.

**Problema 2:** Durante la conexión TCP, el puerto de control 29999 puede enviar comandos, pero el puerto de movimiento 30003 no puede enviar comandos.

**Solución:** Si la cola de movimiento está bloqueada, puede intentar reabrir la cola enviando los comandos clearerror() y continue() a través del puerto 29999.

**Problema 3:** Cómo juzgar si el comando de movimiento del robot está en su lugar o no.

**Solución:** Se puede juzgar enviando un comando Sync (comando de sincronización). También se puede juzgar comparando las coordenadas cartesianas del punto objetivo con las coordenadas cartesianas reales del robot.

# 7. Ejemplo (Demo)
* Dobot-Demo realiza el control TCP del robot y otras interacciones. Se conecta al puerto de control, puerto de movimiento y puerto de retroalimentación del robot respectivamente. Envía comandos de movimiento al robot y maneja el estado anormal del robot, etc.

1. Hilo principal (Main thread): Conéctese al puerto de control, puerto de movimiento y puerto de retroalimentación del robot respectivamente. Habilite (Enable) el robot.

![](./picture/main_en.png)

2. Hilo de estado de retroalimentación (Feedback status thread): Retroalimentación en tiempo real de la información de estado del robot.

![](./picture/feed_en.png)

3. Hilo de movimiento del robot (Robot motion thread): Envíe comandos de movimiento al robot.

![](./picture/move_en.png)

4. Hilo de manejo de excepciones (Exception handling thread): Juzgue y maneje el estado anormal del robot.

![](./picture/excetion_en.png)

**Pasos para ejecutar la Demo:**

1. Obtenga el programa API de desarrollo secundario de Dobot TCP-IP-4Axis-Python-CMD desde GitHub.

```Bash

git clone [https://github.com/Dobot-Arm/TCP-IP-4Axis-Python.git](https://github.com/Dobot-Arm/TCP-IP-4Axis-Python.git)
```

2. Conéctese al robot a través de la interfaz LAN1 y configure la dirección IP local en 192.168.1.X.

Panel de control (Control Panel) >> Redes e Internet (Network and Internet) >> Conexiones de red (Network Connections).

![](./picture/netConnect_en.png)

Seleccione el Ethernet conectado >> Haga clic derecho >> Propiedades (Properties) >> Protocolo de Internet versión 4 (TCP/IPV4).

Modifique la dirección IP a 192.168.1.X.

![](./picture/updateIP_en.png)

3. Abra DobotStudio Pro, conéctese al robot y configure el modo del robot en **TCP/IP secondary development (Desarrollo secundario TCP/IP)**.

![](./picture/checkTcpMode_en.png)

4. Para ejecutar el programa, necesita detectar la biblioteca dinámica. Abra todo el directorio en VsCode/PyCharm y ejecute main.py directamente.

   ![](./picture/runpy.png)

**Problemas comunes (Solución de problemas)**

**Problema 1: ModuleNotFoundError : No module named 'numpy'**

**Solución:** Si el entorno numpy no está instalado, instale numpy: pip install numpy.

**Problema 2: Coordenadas cartesianas de diferentes modelos (MG400/M1pro) en Demo**

**Solución:** Confirme las coordenadas cartesianas del modelo y modifique las coordenadas en Demo.

**Asegúrese de que el robot esté en una posición segura antes de ejecutar la Demo para evitar colisiones innecesarias.**