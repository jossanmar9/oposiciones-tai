# Tema 2. Periféricos, impresión, almacenamiento y videoconferencia

**Programa:** periféricos, conectividad y administración; elementos de impresión, almacenamiento, visualización y digitalización; videoconferencia (ampliación de 2026).

## 1. Clasificación e interfaces

Un periférico amplía capacidades de entrada, salida, almacenamiento o comunicación. Entrada: teclado, ratón, escáner, cámara y micrófono. Salida: monitor, altavoces e impresora. Mixtos: pantalla táctil, impresora multifunción, interfaz de red y almacenamiento externo. Un periférico puede estar integrado físicamente y seguir cumpliendo función de E/S.

La interfaz física define conexión y señal; el protocolo reglas de intercambio; un controlador (driver) permite al sistema operativo gestionar dispositivo. Plug and Play detecta y configura automáticamente cuando existen controladores compatibles. Hot plug permite conectar o desconectar en funcionamiento si hardware y sistema lo soportan; no debe confundirse con extracción segura de almacenamiento con escrituras pendientes.

| Interfaz | Usos y características |
|---|---|
| USB | Serie, periféricos, datos y alimentación; distintas versiones y conectores |
| Thunderbolt | Alta velocidad, datos, vídeo y alimentación según versión/equipo |
| HDMI / DisplayPort | Transporte digital de vídeo y audio |
| VGA / DVI | VGA analógico; DVI variantes digitales/analógicas |
| SATA / eSATA | Almacenamiento interno o externo según variante |
| Ethernet | Red cableada y periféricos de red |
| Bluetooth | Comunicación inalámbrica de corto alcance |
| Wi-Fi | Red inalámbrica local |
| NFC | Comunicación de muy corto alcance |
| PS/2, RS-232 | Interfaces heredadas de teclado/ratón y serie |

USB es bus gestionado por host; hubs amplían puertos y comparten capacidad/energía. USB Type-A, Type-B, micro y Type-C describen conector, no tasa. USB-C reversible puede soportar USB 2.0, velocidades superiores, modos alternativos, USB Power Delivery o vídeo, según dispositivo y cable. No todo USB-C transmite vídeo ni carga a máxima potencia. USB 2.0 High-Speed alcanza 480 Mbit/s teóricos; determinadas variantes USB 3.2 operan a 5, 10 o 20 Gbit/s; USB4 tiene distintas capacidades negociadas. El rendimiento real es inferior por sobrecargas y limitaciones.

Bluetooth clásico se utiliza, por ejemplo, en audio; Bluetooth Low Energy prioriza bajo consumo y admite perfiles específicos, incluido LE Audio cuando soportado. Emparejamiento establece relación de confianza; conexión activa no equivale a emparejamiento. Los dispositivos de red necesitan configuración IP, nombre, conectividad y, en muchos casos, autenticación. Un cable USB puede alimentar sin tener las capacidades de datos esperadas.

## 2. Administración y diagnóstico de periféricos

El sistema operativo enumera dispositivos, asigna recursos y carga controladores. Los identificadores de fabricante y producto ayudan a determinar hardware. Los controladores genéricos pueden habilitar funciones básicas; los específicos incluyen capacidades adicionales. Un firmware incompatible puede causar fallos incluso con controlador adecuado.

En Windows se emplean Administrador de dispositivos, configuración de Bluetooth/impresoras, visor de eventos y herramientas de administración. En Linux, lsusb, lspci, lsblk, dmesg o journalctl, según permisos y distribución, permiten identificar hardware y eventos; udev administra eventos y nodos de dispositivos. El hecho de aparecer en lsusb no garantiza que exista controlador funcional ni permisos de aplicación.

Proceso recomendado:

1. Recoger síntomas y alcance: ¿falla en todos los equipos o solo uno? ¿después de una actualización?
2. Comprobar alimentación, cable probado, puerto, indicadores y conectividad.
3. Verificar detección y estado del dispositivo, driver, firmware y permisos.
4. Comprobar configuración de aplicación y dispositivo predeterminado.
5. Probar con periférico conocido o equipo alternativo; evitar cambios simultáneos.
6. Registrar causa, solución y pruebas; escalar si existe avería física o requiere cambio autorizado.

La gestión en organizaciones incluye inventario, versiones soportadas, restricciones a dispositivos extraíbles, despliegue centralizado de drivers, actualizaciones y eliminación segura de datos de equipos retirados. Una cámara o micrófono requiere permisos de privacidad y política corporativa; no deshabilitar controles generales como solución a una incidencia puntual.

## 3. Sistemas de impresión

Impresora de impacto, como matricial, golpea cinta contra papel y permite formularios multicopia, con ruido y menor calidad gráfica. Inyección de tinta proyecta gotas, adecuada para color y fotografía, puede secarse si no se usa. Láser crea una imagen electrostática en tambor, deposita tóner y lo fija por calor y presión en fusor; suele ser eficiente para volumen documental. Térmica directa oscurece papel termosensible; transferencia térmica usa cinta y resulta útil para etiquetas. Impresión 3D es fabricación aditiva, con técnicas como extrusión de material o resina, distinta de impresión documental.

| Tecnología | Consumible | Aplicación típica |
|---|---|---|
| Matricial | Cinta | Formularios multicopia |
| Inyección | Tinta | Imagen y oficina de volumen moderado |
| Láser/LED | Tóner | Texto y volumen de oficina |
| Térmica directa | Papel especial | Tickets y etiquetas de duración limitada |
| Transferencia térmica | Ribbon y soporte | Etiquetas duraderas |

DPI representa puntos por pulgada; PPM páginas por minuto; IPM imágenes por minuto; tiempo de primera página, ciclo de trabajo y rendimiento del consumible también importan. Dúplex imprime ambas caras; ADF alimenta originales automáticamente y puede escanear ambas caras según modelo. Bandejas, gramajes y formatos condicionan papel. Resolución de impresión no equivale a resolución de escaneo o pantalla. El consumo real de tóner depende de cobertura y documento.

### Flujo y protocolos de impresión

Una aplicación genera trabajo; controlador o sistema de impresión crea formato; spooler lo pone en cola; dispositivo recibe, interpreta y ejecuta. Spooling permite liberar aplicación y gestionar prioridades, pausa y cancelación. PCL y PostScript son lenguajes de descripción/impresión; PDF puede ser formato admitido, según dispositivo. Los controladores host-based pueden convertir más trabajo en el equipo.

La impresión puede ser local por USB, compartida desde servidor o directa por red. IPP permite gestionar trabajos mediante protocolos web y es base de impresión moderna; IPPS protege mediante TLS. LPR/LPD es protocolo tradicional; impresión directa por puerto 9100 es frecuente, pero no implica cifrado/autenticación. CUPS es sistema de impresión en Unix/Linux y otros entornos. Windows ofrece cola de impresión y administración de impresoras y servidores.

Si el trabajo se queda en cola, verificar estado, conexión, cola y spooler, error del dispositivo, papel, consumibles, puerto/IPP, permisos y controlador. Si llega una página ilegible, revisar lenguaje/driver y formato. Manchas repetitivas pueden indicar tambor o rodillos; tóner no fijado puede indicar problema de fusor o configuración de soporte. No tocar fusor caliente ni manipular componentes sin procedimiento de fabricante.

Impresión segura por PIN o liberación autenticada reduce exposición de documentos. Una multifunción puede almacenar trabajos y escaneos: limitar administración, actualizar firmware, borrar datos al retirar equipos, deshabilitar protocolos innecesarios, segmentar red y proteger destinos de escaneo. No compartir credenciales SMTP con todos los operadores.

## 4. Almacenamiento y medios extraíbles

Los medios magnéticos incluyen HDD y cinta. HDD usa sectores en superficies; sectores lógicos y físicos pueden ser de tamaños distintos, como 512e y 4Kn. Latencia incluye búsqueda mecánica y rotacional. SSD usa memoria NAND y controlador, menor latencia y sin partes móviles; desgaste se gestiona mediante nivelación, bloques de reserva y corrección de errores. TRIM informa qué bloques ya no se necesitan y permite optimización del SSD; no equivale a destrucción segura.

| Medio | Ventajas | Limitaciones |
|---|---|---|
| HDD | Capacidad económica | Impactos, latencia mecánica |
| SSD | Rendimiento, baja latencia | Desgaste, coste y recuperación compleja |
| USB flash / SD | Portabilidad | Pérdida, falsificaciones, fiabilidad variable |
| Óptico CD/DVD/BD | Medio removible, distribución | Capacidad/velocidad limitadas |
| Cinta | Alta capacidad y archivo offline | Acceso secuencial |
| NAS | Ficheros en red | Dependencia de red y servicio |
| SAN | Almacenamiento en bloque por red | Complejidad y coste |

El acceso secuencial recorre datos en orden; el directo permite acceder a posición sin leer todo lo anterior. En almacenamiento se miden capacidad, IOPS (operaciones por segundo), latencia y MB/s; una carga aleatoria pequeña no se compara directamente con transferencia secuencial grande. Con 1000 IOPS de 4 KiB, rendimiento teórico 4.096.000 B/s, unos 3,91 MiB/s. La velocidad queda limitada por el componente más lento (dispositivo, bus, controlador, sistema de archivos o red).

Un disco puede tener particiones y sistemas de archivos. MBR usa tabla tradicional; GPT admite mayor flexibilidad y espacio. FAT32 permite amplia compatibilidad pero un archivo máximo de 4 GiB menos un byte. exFAT permite archivos grandes y uso interoperable; NTFS tiene permisos, journaling y otras funciones Windows; ext4 es habitual en Linux. La compatibilidad depende de SO, dispositivo y soporte. Formatear no equivale necesariamente a borrado seguro; técnicas de eliminación deben adecuarse a medio y política. Un sistema de archivos puede montarse en una letra de unidad o directorio.

SMART proporciona indicadores de salud, no garantiza predicción de toda avería. En un pendrive no reconocido, comprobar puerto y detección, gestor de discos/lsblk, partición, sistema de archivos y permisos. Si contiene datos críticos no inicializar ni formatear para comprobar si funciona; preservar medio y seguir procedimiento de recuperación. Un respaldo se verifica restaurándolo. RAID mejora disponibilidad frente a ciertos fallos; no protege por sí solo contra borrado, corrupción, incendio o ransomware.

## 5. Visualización

Un monitor presenta información mediante píxeles. LCD regula luz de retroiluminación; tecnologías IPS/TN/VA difieren en ángulos, contraste y respuesta; OLED emite luz por píxel y ofrece contraste elevado, con riesgos diferenciales de retención/desgaste. No elegir solo por tipo de panel; importan resolución, brillo, contraste, color, frecuencia, latencia, ergonomía y accesibilidad.

| Magnitud | Interpretación |
|---|---|
| Resolución | Número de píxeles (1920×1080, 2560×1440, 3840×2160) |
| Diagonal | Tamaño físico en pulgadas |
| PPI | Densidad de píxeles por pulgada |
| Hz | Refrescos por segundo |
| ms de respuesta | Tiempo de transición de píxel, no igual a latencia total |
| cd/m² | Luminancia o brillo |
| Gama de color | Espacio reproducible; calibración controla precisión |

Un monitor 24 pulgadas de 1920×1080 tiene aproximadamente 92 PPI: raíz cuadrada de 1920²+1080² dividida por 24. A 60 Hz cada refresco dura unos 16,7 ms. Pantalla de 120 Hz requiere refrescos más frecuentes, pero aplicación y GPU deben suministrar cuadros. Resolución nativa ofrece representación directa; escalado de interfaz aumenta legibilidad sin necesariamente bajar resolución.

HDMI y DisplayPort negocian capacidades entre fuente, cable y pantalla; EDID comunica modos admitidos. Un adaptador puede ser pasivo o activo y tener límites de resolución/refresco. USB-C puede transportar vídeo mediante modo alternativo u otras soluciones si ambos extremos lo permiten. En ausencia de señal comprobar entrada seleccionada, cable, alimentación, fuente, resolución soportada y política de multi-monitor; no asumir que el conector físicamente compatible garantiza todas las funciones.

## 6. Digitalización

Escáneres planos, de alimentación y de códigos capturan información física. CCD o CIS son tecnologías de captura; resolución óptica se distingue de interpolada. DPI/PPI de escaneo describe muestras espaciales; profundidad de color bits por píxel; formato de salida depende de finalidad. Escanear a resolución excesiva aumenta volumen sin aportar detalle si supera óptica/original.

Una hoja A4 a 300 ppp tiene aproximadamente 2480×3508 píxeles; en escala de grises de 8 bits ocupa unos 8,30 MiB sin compresión. OCR reconoce texto en imagen y permite búsqueda y edición, pero puede introducir errores. ICR se asocia a reconocimiento más avanzado de escritura; OMR detecta marcas. Código de barras lineal representa datos por barras; QR es código bidimensional con corrección de errores. Un lector no verifica legitimidad del contenido: cuidado con enlaces de QR no confiables.

PDF/A es familia para preservación documental a largo plazo; un PDF/A puede contener imagen sin texto reconocible y no asegura accesibilidad por sí mismo. TIFF y PNG pueden conservar imagen sin pérdida; JPEG aplica compresión habitualmente con pérdida. Deben respetarse metadatos, calidad, firma y condiciones de copia auténtica si digitalización administrativa. Envío de escaneos con datos personales a servicios no autorizados es inadecuado.

## 7. Elementos de videoconferencia

Una videoconferencia combina captura, codificación, transporte, decodificación, reproducción y control. Los elementos son cámara, micrófono, altavoces/auriculares, pantalla, equipo cliente o terminal de sala y red. Los sistemas de sala pueden incluir cámara PTZ (giro, inclinación, zoom), micrófonos de matriz, control táctil y hardware de cancelación de eco. UVC es clase USB frecuente para vídeo; UAC para audio. Una cámara puede requerir controlador específico para funciones avanzadas.

| Elemento | Aspecto de calidad |
|---|---|
| Cámara | Resolución, FPS, enfoque, campo visual, luz |
| Micrófono | Patrón polar, ganancia, relación señal/ruido |
| Altavoz/auricular | Volumen, inteligibilidad y realimentación |
| Códec | Compresión, latencia, compatibilidad |
| Red | Caudal, latencia, jitter, pérdida de paquetes |
| Aplicación | Identidad, permisos, moderación, accesibilidad |

Vídeo H.264, H.265/HEVC, VP8/VP9 y AV1 son familias de códecs; audio Opus, AAC y otros según sistema. Resolución y cuadros por segundo afectan tasa; vídeo 1080p no exige tasa fija universal: compresión, movimiento, códec y configuraciones influyen. Ancho insuficiente puede provocar reducción adaptativa de calidad o cortes. Jitter es variación de retardo; un buffer puede suavizar a costa de latencia. Pérdida de paquetes afecta audio/vídeo en tiempo real. QoS prioriza tráfico según política pero no crea ancho de banda.

SIP sirve para señalización de sesiones; RTP transporta flujos multimedia, RTCP ofrece información de control; SRTP protege medios. WebRTC es conjunto de tecnologías para comunicaciones en tiempo real en aplicaciones y navegadores; ICE facilita establecimiento con candidatos, STUN ayuda a descubrir conectividad y TURN retransmite cuando no hay camino directo. La arquitectura puede usar MCU (mezcla medios) o SFU (reenvía flujos selectivamente). Un servicio concreto puede utilizar mecanismos propios. El cifrado en tránsito no implica necesariamente extremo a extremo si intermediarios acceden a medios.

### Diagnóstico de problemas de audio/vídeo

Si nadie oye al usuario, verificar silencio físico y en aplicación, micrófono seleccionado, permisos del navegador/SO, entrada detectada y señal. Si eco, usar auriculares, reducir realimentación, verificar cancelación de eco y evitar varios equipos con altavoces activos en misma sala. Si vídeo negro, comprobar obturador, permisos, otro programa usando cámara, conexión/driver, iluminación y fuente. Si imagen entrecortada, revisar estadísticas de red, Wi-Fi frente a cable, carga de CPU/GPU, resolución y otras aplicaciones. Contrastar si fallo afecta a todos o una ubicación.

La organización debe configurar reuniones con autenticación, permisos, sala de espera cuando proceda, control de pantalla compartida, grabación autorizada y tratamiento de datos. Subtítulos, transcripción, navegación por teclado y contraste favorecen accesibilidad; transcripciones pueden contener errores y datos sensibles.

## 8. Ampliación: conexión, flujos de E/S y soporte de equipamiento

### Controladores, buses y clases de dispositivos

Los periféricos modernos suelen describir sus capacidades durante enumeración. En USB, el host asigna dirección y lee descriptores de dispositivo, configuración, interfaz y endpoints. Un dispositivo compuesto puede ofrecer varias funciones, como cámara con micrófono. Los cuatro tipos de transferencia USB son control, bulk, interrupt e isochronous. Control permite configuración; bulk transporta grandes volúmenes con comprobación y reintentos, sin garantizar latencia; interrupt permite consultas periódicas de eventos pequeños, como teclado; isochronous reserva oportunidades temporales para tráfico como audio/vídeo, con compromiso diferente ante errores. Aquí “interrupt” es una clase de transferencia USB, no equivale a que el dispositivo desencadene directamente una interrupción de CPU.

HID es una clase de dispositivos de interfaz humana; UVC y UAC son clases de vídeo y audio; almacenamiento masivo puede usar USB Mass Storage o UASP según soporte. Un hub pasivo alimentado desde bus comparte presupuesto de energía; uno con fuente propia puede disponer de más potencia, pero sigue sujeto a las especificaciones de cada puerto. USB Power Delivery negocia perfiles de alimentación; no toda fuente, cable y equipo permite iguales niveles. Un dock combina conexiones y puede depender del ancho de banda del enlace ascendente; un monitor de alta resolución y una unidad rápida simultáneamente pueden competir por recursos. Para diagnosticar se prueba un dispositivo directamente en puerto conocido y se separa problema de alimentación de problema de enumeración.

### Impresión: tratamiento de trabajos y diagnóstico por capas

En una red de oficina, instalar una cola en cada puesto no es lo mismo que compartir una cola central. Con gestión central, el servidor conserva configuración, permisos y colas; la aplicación cliente envía trabajos con parámetros. Un controlador transforma el documento según el modelo de impresión. Una impresora capaz de interpretar PostScript recibe una descripción de página; otras requieren datos rasterizados. PCL, PostScript, PDF directo y formatos rasterizados pueden coexistir. IPP permite consultar atributos, capacidades y estado de trabajos. IPPS utiliza TLS; el servidor y dispositivos requieren certificados y políticas apropiadas para evitar confiar en endpoints incorrectos.

En Windows se puede consultar el estado de impresoras y trabajos desde Configuración o las herramientas de administración, y mediante Get-Printer y Get-PrintJob de PowerShell cuando disponibles. En CUPS, lpstat muestra estado de colas, lp envía trabajos, cancel cancela trabajos cuando el usuario tiene permisos. Una cola detenida puede ser consecuencia y no causa de error de dispositivo. Reiniciar un servicio sin identificar dependencia puede perder trabajos; en un servidor compartido se considera el impacto y se coordina el cambio.

Hay problemas físicos distintos de los de comunicación. Si una página de prueba generada desde panel de impresora también falla, el problema probablemente no depende del controlador del puesto. Desplazamiento o imágenes repetidas pueden apuntar a consumible o componentes de transporte/fijación. Si una impresión sale con caracteres extraños solo desde cierta aplicación, comparar otro documento, formato y driver antes de reemplazar hardware. Si imprime desde otro equipo, comprobar permisos de cola y configuración del cliente. Si todos fallan, probar resolución de nombre, conectividad, estado del dispositivo y servicio compartido.

En gestión de costes importa distinguir velocidad nominal, número de páginas recomendado mensual y ciclo máximo; el coste por página incluye consumibles y mantenimiento, no solo el precio de adquisición. Para 15 000 páginas al mes y cartuchos de rendimiento declarado de 5 000 páginas, la estimación simple es tres cartuchos, pero cobertura, limpiezas, calibraciones y mezcla de páginas alteran el resultado. En impresión confidencial se autentica al usuario para liberar trabajo; evitar conservar datos en disco del dispositivo más tiempo del necesario.

### Almacenamiento: mecanismos y cálculos

Los HDD se organizan físicamente con platos, cabezales y pistas; la dirección LBA presenta un espacio de bloques lógico al sistema. La latencia rotacional media es media vuelta: en un disco de 7200 rpm, una vuelta dura 60/7200 = 8,33 ms y la espera rotacional media es 4,17 ms. A esto se añaden tiempo de búsqueda, transferencia, controlador y cola. Por ello una unidad que ofrece buen caudal secuencial puede rendir mal en accesos dispersos de 4 KiB.

Una celda NAND puede almacenar distintos números de bits: SLC (uno), MLC en uso habitual de mercado (dos), TLC (tres), QLC (cuatro). Mayor densidad proporciona capacidad, con compromisos de resistencia y prestaciones. Un controlador traduce direcciones lógicas a páginas físicas (FTL), gestiona desgaste y bloques defectuosos; la programación y borrado tienen granularidades distintas. La amplificación de escritura expresa escrituras físicas respecto a las lógicas. La especificación TBW describe volumen total escrito bajo condiciones del fabricante, no una fecha de fallo garantizada. Una caché pseudo-SLC puede acelerar escrituras iniciales; cuando se agota, transferencia sostenida puede caer. En SSD NVMe, múltiples colas facilitan paralelismo, aunque el rendimiento de cargas pequeñas depende de latencia y profundidad de cola.

Ejemplo: se copian 40 GiB a través de un dispositivo que mantiene 80 MiB/s. 40 × 1024 / 80 = 512 s, 8 min 32 s aproximadamente. Si la unidad tiene velocidad inicial de 400 MiB/s pero tras 8 GiB cae a 80 MiB/s, tiempo calculado por tramos = 8192/400 + 32768/80 = 430,08 s. El caudal medio se calcula dividiendo total por tiempo total, no promediando directamente las dos velocidades.

En almacenamiento de red, un NAS presenta ficheros mediante protocolos como SMB o NFS; un SAN presenta bloques a clientes autorizados, por ejemplo mediante Fibre Channel o iSCSI. Un sistema de ficheros sobre bloques compartidos requiere coordinación para acceso concurrente; no montar simultáneamente un sistema de ficheros ordinario de solo un host en varios servidores esperando coherencia. Una instantánea conserva una vista lógica de un estado, frecuentemente mediante copy-on-write; puede depender de la misma unidad, no sustituye respaldo independiente. El bloque IV desarrollará RAID, copias y administración de almacenamiento.

### Escaneo, monitores y vídeo: calidad medida y percibida

Una pantalla de color puede recibir señales RGB o YCbCr. En vídeo, submuestreo de crominancia reduce resolución de color frente a luminancia, habitual en compresión; 4:4:4 conserva la resolución completa de los tres componentes, mientras 4:2:0 reduce las muestras de crominancia. Para texto fino y escritorio, diferencias pueden ser perceptibles. HDR implica rango dinámico, requisitos de señal, pantalla y contenido; no significa únicamente más píxeles. La profundidad de 8 bits por canal permite 256 niveles por componente; 10 bits, 1024. El perfil de color y funciones de transferencia ayudan a representar tonos correctamente. Si una pantalla se ve borrosa, comprobar resolución nativa, escalado, nitidez, señal y configuración antes de asumir fallo del panel.

En digitalización, resolución debe ajustarse al fin. Escanear un A4 a 600 ppp genera aproximadamente cuatro veces los píxeles que a 300 ppp, porque aumenta por dos cada dimensión. Si un documento de 20 páginas escaneado a 300 ppp en color ocupa aproximadamente 25 MiB sin compresión por página, se necesitan 500 MiB antes de comprimir. Una resolución mayor no recupera detalles perdidos del original. Se recomienda controlar inclinación, recorte, legibilidad de sellos y bordes, páginas omitidas, anverso y reverso y correspondencia con índice. OCR requiere especial atención a números de identificación y códigos: confundir O con 0 puede invalidar búsquedas. Digitalización de archivo administrativo y escaneo interno no son necesariamente el mismo procedimiento jurídico.

### Diseño de una sala de videoconferencia

Una sala con ocho asistentes necesita cobertura de audio inteligible y vídeo suficiente del interlocutor, no simplemente cámara de máxima resolución. Se evalúa distancia, acústica, ruido de climatización, iluminación frontal, ángulo de visión, accesibilidad y posibilidad de conectar portátil invitado. Micrófonos omnidireccionales captan alrededor; cardioides priorizan una dirección; matrices pueden utilizar beamforming para orientar captación. Ganancia demasiado alta amplifica ruido y puede saturar. Cancelación de eco acústico estima y elimina contribución del sonido reproducido a lo captado; supresión de ruido trata otros elementos, y control automático de ganancia ajusta nivel. No son la misma técnica.

Para una llamada multipunto, un cliente con varios flujos recibe y procesa diferentes tasas. Un SFU puede entregar una capa de vídeo distinta según pantalla y capacidad; en MCU se mezclan medios y se reciben composiciones. Si se reservan 3 Mbit/s de subida para vídeo principal, 0,1 para audio y 1,5 para compartir pantalla, suma orientativa 4,6 Mbit/s antes de sobrecarga; se necesita margen, y el consumo de bajada puede diferir. Es importante medir ambas direcciones. Una red con elevado ancho de banda pero jitter o pérdida significativa puede producir problemas de conversación. Los controles de red y NAT deben permitir solo flujos autorizados según documentación de la plataforma, evitando abrir todos los puertos como solución genérica.

Pruebas de aceptación: llamada a usuario remoto, comunicación bidireccional, compartir contenido, alternar fuente, reproducir subtítulos si procede, ajustar volumen y verificar recuperación tras desconexión. Asegurar acceso autenticado, permisos de moderación y grabación, cartelería o aviso cuando corresponda, y cumplir política de tratamiento de datos. Registrar conexiones y procedimiento de uso breve para reducir incidencias recurrentes.

## 9. Autoevaluación

1. ¿USB-C define automáticamente velocidad y función de vídeo? No, el conector no determina todas las capacidades.
2. ¿Qué diferencia hay entre spooler y controlador? Cola/gestión de trabajos frente a adaptación al dispositivo.
3. ¿Qué medio utiliza acceso típicamente secuencial para archivo? Cinta.
4. ¿Cuánto tarda idealmente transferir 2 GB a 200 Mbit/s? 80 s.
5. ¿Qué diferencia hay entre 60 Hz y 60 FPS? Refresco de pantalla frente a cuadros producidos por fuente.
6. ¿OCR garantiza texto perfecto? No; requiere revisión.
7. ¿Qué función tiene TURN? Retransmitir tráfico cuando conexión directa no es viable.
8. ¿Una videollamada cifrada en tránsito tiene necesariamente cifrado de extremo a extremo? No.
9. ¿Formatear un SSD borra de manera segura todos sus datos? No necesariamente.

**Fuentes:** [USB-IF, especificaciones y documentación](https://www.usb.org/documents); [CUPS](https://openprinting.github.io/cups/); [Microsoft, impresión y dispositivos](https://learn.microsoft.com/en-us/windows-hardware/drivers/print/); [IETF, RTP RFC 3550](https://www.rfc-editor.org/rfc/rfc3550); [W3C, WebRTC](https://www.w3.org/TR/webrtc/); [IETF, ICE RFC 8445](https://www.rfc-editor.org/rfc/rfc8445).
