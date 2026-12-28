# Tema 6. Sociedad de la información, identidad y firma electrónica

**Programa:** sociedad de la información; identidad y firma electrónica, régimen jurídico; DNI electrónico; Agenda Digital para España.

## 1. Sociedad de la información

Las tecnologías de información y comunicaciones permiten crear, procesar, compartir y reutilizar información a escala. En la Administración, su valor no reside únicamente en digitalizar formularios: permite interoperabilidad, servicios proactivos, trazabilidad, acceso remoto y simplificación de procedimientos. También genera riesgos de exclusión digital, dependencia tecnológica, concentración de datos, ciberataques y usos discriminatorios.

La Ley 34/2002 (LSSI) regula servicios de la sociedad de la información y contratación electrónica. Se consideran, en términos legales, servicios prestados normalmente a título oneroso, a distancia, por vía electrónica y a petición individual del destinatario, incluyendo actividades económicas financiadas indirectamente. La norma aborda información general del prestador, contratación electrónica, comunicaciones comerciales, obligaciones de determinados intermediarios y régimen sancionador. No todos los servicios públicos electrónicos son por sí mismos servicios económicos sujetos a LSSI.

La contratación electrónica tiene validez cuando concurren requisitos generales; no es necesario acuerdo previo sobre empleo de medios electrónicos. La LSSI establece obligaciones de información antes y después del contrato y reglas para comunicaciones comerciales. Las cookies y dispositivos de almacenamiento o acceso a información del equipo del usuario requieren consentimiento informado salvo supuestos técnicos exceptuados por art. 22.2.

## 2. Identidad, autenticación, firma y autorización

| Concepto | Pregunta que responde |
|---|---|
| Identificación | ¿Quién declara ser el sujeto? |
| Autenticación | ¿Puede demostrarlo mediante credencial? |
| Autorización | ¿Qué puede hacer tras autenticarse? |
| Firma electrónica | ¿Cómo vincula identidad y voluntad al documento? |
| Sello electrónico | ¿Cómo acredita origen e integridad una persona jurídica? |
| Sello de tiempo | ¿Cómo se vinculan datos a una fecha y hora? |

Los factores de autenticación son conocimiento (contraseña/PIN), posesión (tarjeta o llave) e inherencia (biometría). MFA combina factores independientes; dos contraseñas no son dos factores. Un certificado digital vincula datos de validación con una identidad conforme a la política del prestador. No contiene necesariamente la clave privada; esta debe permanecer bajo control autorizado.

La criptografía asimétrica usa pares de claves. Para firmar se calcula resumen criptográfico del documento y se genera firma con clave privada; la validación usa clave pública, documento original, cadena de confianza y comprobaciones de vigencia, revocación y políticas. Cambiar documento invalida integridad de la firma. Firmar no cifra por defecto el documento; la confidencialidad requiere mecanismo de cifrado independiente.

## 3. Régimen jurídico: eIDAS

El Reglamento (UE) 910/2014 (eIDAS) armoniza identificación electrónica y servicios de confianza. El Reglamento (UE) 2024/1183 lo modifica para establecer marco europeo de identidad digital, incluida cartera europea de identidad digital. La Ley 6/2020 complementa eIDAS en España y deroga la antigua Ley 59/2003. Conviene estudiar definiciones y efectos jurídicos del texto consolidado.

| Firma | Requisitos esenciales |
|---|---|
| Electrónica | Datos asociados a otros datos utilizados por firmante para firmar |
| Avanzada | Vinculada de forma única, identifica, bajo control del firmante con alto nivel de confianza y detecta cambios posteriores |
| Cualificada | Avanzada, creada con dispositivo cualificado y basada en certificado cualificado |

No puede negarse efecto jurídico o admisibilidad como prueba a una firma por ser electrónica o no cualificada. La cualificada tiene efecto equivalente a firma manuscrita en eIDAS. Ello no significa que toda firma no cualificada carezca de validez. La identificación electrónica en eIDAS tiene niveles bajo, sustancial y alto; no corresponden automáticamente a categorías ENS básica, media y alta.

Los sellos electrónicos se vinculan a personas jurídicas, acreditando origen e integridad. El sello de tiempo cualificado se beneficia de presunción de exactitud de fecha/hora e integridad de datos vinculados. Otros servicios de confianza incluyen entrega electrónica certificada, autenticación de sitios web, conservación y, tras reforma eIDAS, nuevos servicios como acreditaciones electrónicas de atributos y archivo electrónico. Los prestadores cualificados cumplen requisitos específicos, supervisión y figuran en listas de confianza.

Los certificados tienen períodos de validez y pueden ser revocados; la validación puede consultar listas CRL o protocolo OCSP. Los formatos habituales de firma son CAdES (estructuras CMS), XAdES (XML), PAdES (PDF) y contenedores ASiC. Una firma con sello temporal y evidencias de validación permite preservar verificabilidad a largo plazo conforme a perfiles y conservación adecuada.

## 4. Ley 39/2015 y firma en procedimientos

La Ley 39/2015 distingue sistemas de identificación (art. 9) y firma (art. 10), incluyendo sistemas basados en certificados cualificados de firma o sello y otros admitidos con requisitos legales. La regla del art. 11 es suficiente identificación para actuaciones ordinarias. Se requiere firma para formular solicitudes, presentar declaraciones responsables o comunicaciones, interponer recursos, desistir de acciones y renunciar a derechos.

Las Administraciones pueden usar sello electrónico y código seguro de verificación para actuaciones administrativas automatizadas (Ley 40/2015, arts. 41-42). Para actuaciones del personal, se emplean sistemas de firma del titular del órgano o empleado público conforme art. 43. El CSV permite cotejar autenticidad de copia mediante acceso a sede, no significa que el documento deba quedar accesible públicamente sin control cuando contenga datos protegidos.

La cartera europea de identidad digital permite acreditar identidad y atributos de forma interoperable y selectiva, conforme a eIDAS modificado. No debe confundirse con una mera fotografía de un documento ni con una contraseña compartida; su implantación y aceptación siguen disposiciones y plazos europeos.

## 5. DNI electrónico

El DNI acredita identidad y datos personales, incluida nacionalidad española en los términos normativos. El Real Decreto 255/2025 regula el DNI en versiones física y digital y deroga al RD 1553/2005. La Dirección General de la Policía se ocupa de expedición en los términos previstos. El DNIe físico incorpora chip y certificados para autenticación y firma cuando proceda. Sus claves privadas quedan protegidas en dispositivo; el acceso exige PIN y condiciones de uso.

Debe distinguirse la vigencia del documento y la de sus certificados, que pueden caducar antes. El portal oficial del DNIe publica procedimientos de renovación, desbloqueo y actualización. Con carácter general, la validez del documento varía según edad (dos años para menores de cinco; cinco entre cinco y menos de treinta; diez entre treinta y menos de setenta; permanente a partir de setenta), con excepciones normativas. La versión digital del DNI tiene sus propios supuestos y fases de aceptación regulados; no presumir equivalencia universal de una captura de pantalla.

Ejemplo de soporte: si un usuario puede leer el DNI pero falla la firma, comprobar lector, controladores/middleware, certificados y estado de PIN, reloj del sistema, compatibilidad del navegador o cliente de firma; no solicitar nunca transmisión de PIN ni clave privada. Si el certificado está revocado, no resolver ignorando comprobación de confianza.

## 6. Agenda Digital para España

La Agenda Digital para España de 2013 fue marco de políticas de TIC, conectividad, economía digital, administración electrónica, confianza digital, investigación y competencias. España Digital 2025 y su actualización España Digital 2026 continúan y reorganizan objetivos de transformación digital. Distinguir iniciativas por periodo: no memorizar indicadores de una agenda histórica como si fueran metas actuales.

La estrategia incluye conectividad y despliegue de redes, capacitación, ciberseguridad, digitalización de empresas y Administraciones, economía del dato, inteligencia artificial y servicios digitales. Se relaciona con la Década Digital europea y sus objetivos de competencias, infraestructuras, digitalización empresarial y servicios públicos. En sector público se materializa mediante plataformas comunes, atención multicanal, automatización, accesibilidad y gestión segura del dato.

## 7. Autoevaluación

1. ¿Firmar electrónicamente garantiza confidencialidad por sí solo? No.
2. ¿Qué efecto jurídico específico tiene una firma cualificada? Equivalencia a manuscrita.
3. ¿Qué nivel de eIDAS es equivalente automáticamente a ENS alto? Ninguno.
4. ¿Se exige siempre firma para consultar expediente? No; regla general es identificación suficiente salvo casos legales.
5. ¿Un PIN y una contraseña forman MFA de dos factores? No, ambos son conocimiento.

**Fuentes:** [Ley 34/2002](https://www.boe.es/buscar/act.php?id=BOE-A-2002-13758); [Ley 6/2020](https://www.boe.es/buscar/act.php?id=BOE-A-2020-14046); [eIDAS](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:32014R0910); [Reglamento 2024/1183](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:32024R1183); [RD 255/2025](https://www.boe.es/eli/es/rd/2025/04/01/255); [DNI electrónico](https://www.dnielectronico.es/); [España Digital](https://espanadigital.gob.es/).
