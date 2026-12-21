# Política de privacidad

Cómo trata tu información MarsDawn, la app de Markdown para Mac, iPhone y iPad.

Última actualización: 2026-12-20

> **Por omisión, la app MarsDawn no recopila ningún dato sobre ti.** No hay cuenta ni publicidad. Las estadísticas de uso opcionales permanecen desactivadas hasta que elijas *Compartir*, y tus documentos y tus ajustes se quedan en tus dispositivos.

## El sitio web

La app y este sitio web son dos cosas distintas. La analítica del sitio web no se aplica a la app, y la app no recopila nada por omisión (las estadísticas de uso opcionales dentro de la app se describen más abajo). Una visita al sitio web solo puede registrarse aquí, en marsdawn.southern-light.dev.

Este sitio usa **Google Analytics 4**, cargado mediante **Google Tag Manager**. Todos los visitantes empiezan con la analítica denegada: el modo de consentimiento (Consent Mode) de Google solo envía un ping sin cookies, sin cookie de analítica y sin identificador persistente, hasta que eliges *Aceptar* en el aviso. Si eliges *Rechazar*, o no eliges nada, todo sigue así; y si eliges *Rechazar* después de haber aceptado, la analítica se desactiva de inmediato y se eliminan las cookies que se indican abajo. Puedes cambiar tu elección en cualquier momento con el enlace «Ajustes de cookies» del pie de cada página. La elección en sí se guarda solo en el almacenamiento local de tu navegador, nunca en una cookie nuestra. Los miembros del equipo también pueden guardar un indicador interno en el almacenamiento local de su navegador mediante un parámetro de URL para que este sitio no cargue Google Tag Manager ni envíe solicitudes de analítica; los visitantes normales no tienen este indicador y no se ven afectados.

Una vez que aceptas, Google Analytics instala sus propias cookies (`_ga` y `_ga_<measurement id>`) y registra:

- **Páginas vistas y referente.** Qué página se vio y, cuando el navegador la envía, la dirección de procedencia.
- **Ubicación aproximada, dispositivo y navegador.** Una ubicación aproximada derivada de tu dirección IP (como mucho, a nivel de ciudad), tu tipo de dispositivo, tu sistema operativo y tu navegador. Nada de ello es lo bastante preciso para identificarte.
- **Clics salientes y profundidad de desplazamiento.** La medición mejorada de Google Analytics registra los clics que salen del sitio, como el enlace al Mac App Store, y hasta dónde te desplazas en una página.
- **Direcciones IP.** Google Analytics 4 no registra ni almacena direcciones IP.
- **Lo que no se registra.** Ninguna cuenta, porque el sitio no tiene. Ningún documento, ni nada de lo que escribes. Ninguna publicidad entre sitios, ni ningún perfil tuyo. Las solicitudes que hace la app de archivos de tema en `/themes/` se omiten y no se reenvían. El simulador de temas y la galería en `/themes/new/` y `/themes/gallery/` se ejecutan por completo en tu navegador y tampoco envían datos de tema a Google Analytics.
- **Conservación.** Google conserva estos datos durante 14 meses y después los elimina.
- **Dónde se tratan.** Google Tag Manager y Google Analytics los opera Google; tus datos pueden tratarse en Estados Unidos y en otros países donde Google opera.
- **El proveedor de alojamiento.** Cloudflare aloja el sitio y, como cualquier proveedor de alojamiento, ve tu dirección IP mientras responde a la solicitud. Ese registro pertenece al proveedor. No es la analítica descrita arriba.

## Estadísticas de uso opcionales en la app

Por omisión, la app MarsDawn no recopila ningún dato de uso. En las versiones que ofrecen **Estadísticas de uso** opcionales (introducidas en iOS 1.1.0 y Mac 1.2.4), la recopilación permanece desactivada a menos que elijas *Compartir* en el aviso de consentimiento o actives *Compartir estadísticas de uso* en Ajustes. Elegir *No compartir*, cerrar el aviso o ignorarlo mantiene la recopilación desactivada y no afecta a ninguna función.

Puedes cambiar tu elección en cualquier momento en Ajustes (*MarsDawn › Ajustes… › Privacidad* en Mac, o el botón Ajustes en la pantalla de inicio en iPhone y iPad). Desactivar *Compartir estadísticas de uso* detiene la recopilación de inmediato, restablece el identificador y los datos de analítica de la app en tu dispositivo y borra el historial de lectura local guardado para contar las reaperturas. Los datos ya enviados no se eliminan.

Cuando *Compartir estadísticas de uso* está activado, MarsDawn usa **Google Analytics for Firebase** para registrar:

- **Uso de funciones y tipos de documento.** Eventos generales como abrir o leer un documento (usando intervalos amplios de tiempo activo y profundidad de desplazamiento), usar el esquema, la búsqueda o los enlaces, las acciones de envío a IA (el tipo de acción, el asistente que elegiste y el número de líneas como intervalo, nunca el texto), exportar, imprimir, compartir, pasos de prueba o compra y errores al abrir, junto con el tipo de documento (`md`, `pdf`, `html`, `json`, `yaml`, `txt`, `image` u `other`).
- **Señales que se determinan en tu dispositivo.** Cómo se abrió un documento (por ejemplo, desde el Finder, la barra lateral o la línea de comandos); si ya lo habías abierto antes y si ha cambiado desde entonces; cuánto hace que se modificó por última vez, como intervalo; si parece el resultado de un agente (está en una carpeta `.claude/plans`, se abrió con el comando `marsdawn`, se modificó menos de un minuto antes o se creó con *Nuevo a partir del portapapeles*); si cambió mientras estaba abierto y si después viste el cambio; y, para el resultado de un agente, un indicio de que lo revisaste (por ejemplo, usaste *Copiar para IA*, o te moviste por él con el esquema o la búsqueda y seguiste leyendo), con el tiempo transcurrido desde que se escribió, como intervalo. Los eventos de una misma lectura comparten un identificador aleatorio creado para esa lectura. Ninguno de ellos incluye el nombre, la ruta ni el contenido del archivo.
- **Eventos propios de Firebase.** Firebase también puede registrar por su cuenta algunos eventos básicos, como la primera apertura, el comienzo de una sesión y las actualizaciones de la app o del sistema operativo.
- **Contexto de la app y del dispositivo.** La versión de la app, la plataforma (`mac` o `ios`), el modelo del dispositivo y la versión del sistema operativo.
- **Identificador aleatorio de app.** Un identificador de instancia de app de Firebase generado aleatoriamente. No está vinculado a tu identidad ni a tu cuenta de Apple.
- **Región aproximada.** Una región aproximada deducida de tu dirección IP. La recopilación de datos detallados de la ubicación y del dispositivo está desactivada en Google Analytics.
- **Estado de compra y licencia.** Tu estado general de licencia (`trial`, `unlocked` o `expired`) y eventos de prueba, compra o restauración. Los datos de pago permanecen en Apple.
- **Lo que nunca se recopila.** MarsDawn nunca recopila el contenido de los documentos, los nombres de archivo, las rutas de archivo, el texto del portapapeles ni nada de lo que escribes. No se usa para publicidad y no hay seguimiento entre apps.
- **Conservación y tratamiento.** Google conserva estos datos durante 14 meses y después los elimina. Google Analytics for Firebase lo opera Google; los datos pueden tratarse en Estados Unidos y en otros países donde Google opera.

**Historial de lectura en tu dispositivo.** Mientras *Compartir estadísticas de uso* está activado, MarsDawn guarda un registro de hasta 500 archivos que abres, para poder saber si volviste a abrir un archivo o si ha cambiado. El registro contiene un hash SHA-256 con sal de la ruta del archivo, además del tamaño del archivo, su fecha de modificación y la última vez que lo abriste. Solo se aplica el hash a la ruta. MarsDawn no envía la sal, los hashes, los tamaños ni las horas exactas. Como otros ajustes de la app, este registro puede incluirse en las copias de seguridad de tu dispositivo.

## Encuesta de lanzamiento

Del 26 de octubre al 8 de noviembre de 2026, MarsDawn realizó una breve encuesta en Formularios de Google. Rellenarla dependía de ti, y durante la encuesta la propia app no recopiló nada.

- **Qué se recopila.** Tus respuestas y la dirección de correo electrónico que escribas. Nada más.
- **El correo electrónico.** Se usa para enviar un código a las primeras 500 personas que respondan. Si no marcas la casilla de avisos de novedades, se elimina en los 30 días siguientes al envío de los códigos. Si la marcas, se conserva solo para enviarte correos sobre nuevas versiones de MarsDawn, cada uno con un enlace para darte de baja con un clic, hasta que te des de baja.
- **Las respuestas.** Al cerrar la encuesta se conservan sin el correo electrónico y pueden aparecer de forma anónima y agregada en un resumen publicado.
- **Nunca se comparten ni se venden,** y nunca se usan para nada más.
- **Dónde se almacenan.** Formularios de Google guarda las respuestas en Google, conforme a la política de privacidad de Google.
- **Eliminación.** Para que eliminemos antes tu respuesta o tu correo electrónico, escribe a support@southern-light.dev.

## Lo que se queda en tu Mac

- **Tus documentos.** MarsDawn solo lee y escribe los archivos y carpetas que abres, guardas o eliges. La app nunca los sube a ningún sitio.
- **Tus ajustes.** El aspecto, el tema de la vista previa, la disposición de las ventanas y la preferencia de imágenes se guardan en las preferencias propias de la app, en tu Mac.
- **El acceso a carpetas que concedes.** Cuando dejas que MarsDawn muestre imágenes o archivos de página de una carpeta, o eliges una carpeta de notas, la app guarda un marcador de macOS para poder volver a abrir esa carpeta. Una carpeta que abres en la barra lateral sigue siendo legible y modificable por MarsDawn hasta que la eliminas en Ajustes, no solo mientras su ventana está abierta. Puedes eliminar carpetas en cualquier momento en MarsDawn › Ajustes.

## Cuándo usa MarsDawn internet

MarsDawn funciona totalmente sin conexión. Solo se conecta a internet **cuando tú lo eliges**, para un documento que hace referencia a la web, para un enlace que pegas en *Abrir URL…*, para la galería de temas o para enviar estadísticas de uso si las activaste. Para los documentos:

- **Documentos Markdown.** Las imágenes web están bloqueadas por omisión. Solo se cargan después de que hagas clic en *Cargar imágenes* en la vista previa o elijas *Visualización › Cargar imágenes web*, o si activas *Cargar imágenes remotas automáticamente* en Ajustes. Descargarlas en la carpeta del documento es otro comando, descrito más abajo. Nada más de lo que menciona un documento Markdown se carga desde la web.
- **Documentos HTML.** Un documento HTML se abre de forma estática: su código no se ejecuta y no se carga nada desde la web. Si un documento contiene código que podría ejecutarse, puedes elegir *Visualización › Ejecutar este documento* para ese documento. Su código se ejecuta entonces hasta que lo detengas, el documento se vuelva a cargar o cierres la ventana. Esa elección nunca se recuerda y no es un ajuste. Mientras se ejecuta, el documento puede enviar datos por la red y leer imágenes, hojas de estilo, tipos de letra y archivos multimedia de su carpeta y de las carpetas que contiene. El código que se ejecuta puede incluir código que el documento descarga de sitios https. Ese código no está en el archivo y puede cambiar en cualquier momento. Esos sitios ven la solicitud, como cualquier sitio web. El código de direcciones http no se ejecuta.

MarsDawn carga contenido web solo por https. Una dirección http simple nunca se carga, con ningún ajuste, y MarsDawn no la reescribe a https. En un documento Markdown, la vista previa muestra un marcador de posición en su lugar.

Cuando se carga contenido web, tu Mac lo solicita directamente a los servidores que lo alojan. Como en cualquier solicitud web, esos servidores pueden ver así tu dirección IP y lo que se solicitó. El desarrollador de MarsDawn no recibe nada de esta información.

Los enlaces en los que haces clic en la vista previa se abren en tu navegador web predeterminado, según las prácticas de privacidad de ese navegador. El audio y el video nunca se reproducen solos.

Si eliges *Edición › Descargar imágenes web en la carpeta del documento…* (en Mac, desde la versión 1.2.4) y haces clic en *Descargar* en el cuadro de diálogo que enumera los hosts, MarsDawn descarga las imágenes web https enlazadas en tu documento Markdown directamente de los sitios que las alojan, sin pasar por ningún servidor de MarsDawn. Cada imagen se solicita en la dirección escrita en el documento. Sigue hasta tres redirecciones, y solo a direcciones https; una redirección puede llevar a un host que no figuraba en la lista. Este comando no descarga nada hasta que haces clic en *Descargar*. MarsDawn no añade a la solicitud ninguna cuenta, cookie, contraseña guardada, identificador ni otros datos del documento, y no inicia sesión en ningún sitio. La solicitud indica que la app es MarsDawn; como en cualquier solicitud web, los servidores a los que llega ven tu dirección IP y lo que se solicitó. Las imágenes descargadas se guardan en una carpeta `assets` junto al documento, y sus enlaces en el documento se cambian para apuntar a esos archivos.

Si eliges *Archivo › Abrir URL…* (en Mac, desde la versión 1.2.5), pegas un enlace https público y haces clic en *Abrir*, MarsDawn descarga ese archivo Markdown directamente del sitio que lo aloja, sin pasar por ningún servidor de MarsDawn. En las páginas de archivos y notas de GitHub, Gist, GitLab, Bitbucket y HackMD, solicita en su lugar la dirección de texto sin formato del servicio. Sigue hasta tres redirecciones, y solo a direcciones https. No se descarga nada hasta que haces clic en *Abrir*, y MarsDawn no guarda el enlace. MarsDawn no añade a la solicitud ninguna cuenta, cookie, contraseña guardada, identificador ni datos del documento, y no inicia sesión en ningún sitio. La solicitud indica que la app es MarsDawn; como en cualquier solicitud web, los servidores a los que llega ven tu dirección IP y lo que se solicitó.


Si abres *Ajustes › Aspecto › Obtener más temas…*, eliges *Buscar actualizaciones de temas* o instalas o actualizas un tema, MarsDawn descarga la lista de temas, las vistas previas y los archivos de los temas desde marsdawn.southern-light.dev. Los temas se actualizan automáticamente solo durante estas descargas, nunca en segundo plano. La solicitud no incluye cuenta, identificador, cookie ni datos de documentos; como en cualquier solicitud web, nuestro proveedor de alojamiento, Cloudflare, ve tu dirección IP y qué archivos se solicitaron. *Denunciar tema…* no envía ninguna solicitud desde la app: solo abre un enlace de GitHub o de correo electrónico en tu navegador o en tu app de correo.

## Siri, Atajos y Spotlight

MarsDawn ofrece acciones para Siri, la app Atajos y Spotlight, como crear un documento o agregar una nota. Cuando las usas, el texto que proporcionas se pasa a MarsDawn en tu Mac y se guarda solo donde indica la acción (un documento nuevo, o el archivo `Inbox.md` de la carpeta de notas que elegiste). Lo que dictas a Siri lo trata Apple según la [Política de privacidad de Apple](https://www.apple.com/legal/privacy/).

## Exportar e imprimir

La exportación a PDF y la impresión se hacen en tu Mac. El PDF se guarda donde tú elijas. La impresión pasa por macOS hasta la impresora que selecciones.

## La herramienta de línea de comandos marsdawn

La herramienta de línea de comandos opcional `marsdawn`, que se distribuye por separado, también se ejecuta por completo en tu Mac. Lee el archivo Markdown que indicas y escribe el PDF que pides. Solo carga imágenes web cuando pasas `--allow-remote-images`.

## Menores

Por omisión, la app MarsDawn no recopila datos de nadie, menores incluidos. Incluso cuando las estadísticas de uso opcionales están activadas, la app no recopila cuenta, nombre ni perfil personal, y solo registra los datos de uso descritos arriba. Una visita registrada en el sitio web no es una cuenta y no se usa para identificar a nadie.

## Compras

MarsDawn se vende a través del App Store, para Mac, iPhone y iPad. Apple procesa la compra según sus propias condiciones, y el desarrollador nunca recibe tus datos de pago.

## Cambios en esta política

Si alguna vez MarsDawn empieza a tratar los datos de otra manera, esta página se actualizará antes de que salga esa versión, y la fecha de arriba cambiará.

## Contacto

Preguntas sobre privacidad: [support@southern-light.dev](mailto:support@southern-light.dev)
