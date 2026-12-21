# ¿Heredaste código antiguo? Primero el mapa, luego los cambios.

¿Te toca un proyecto antiguo, de otra persona o tuyo de hace años? No empieces pidiéndole a tu agente que arregle cosas. Pídele primero un recorrido: puntos de entrada, módulos principales, un camino a través de los datos, zonas de peligro y lo que no tiene claro, en un solo archivo Markdown con un diagrama de flujo Mermaid. Después, comprueba ese recorrido contra el código.

## Antes del primer prompt

- Si el proyecto tiene un `CLAUDE.md` o un `AGENTS.md`, ábrelo primero. Claude Code lee `CLAUDE.md` al comienzo de cada sesión y Codex lee `AGENTS.md` antes de empezar a trabajar, así que una instrucción vieja puede llevar a tu agente adonde no esperabas.
- Si el proyecto está en git, ejecuta `git status` y anota lo que ya está modificado.

## 1. Pide un recorrido, no un cambio

```
Voy a hacerme cargo de este proyecto. No edites, muevas ni borres ningún archivo, y no instales nada. No ejecutes la aplicación, las pruebas ni scripts sin preguntarme antes. El único archivo que escribes es TOUR.md.

Lee el código y escribe TOUR.md con estas secciones:

1. Qué hace: tres líneas como máximo.
2. Puntos de entrada: todos los lugares donde empieza la ejecución (servidores, comandos de CLI, tareas cron, workers de colas), cada uno con su ubicación y el nombre de la función.
3. Módulos principales: una fila para cada uno: ruta, para qué sirve, quién lo llama.
4. Un camino de principio a fin: elige el punto de entrada más importante y síguelo paso a paso, desde los datos que entran hasta el resultado guardado. Cada paso indica su ubicación y su función.
5. Un diagrama de flujo Mermaid de ese camino: un nodo por paso, numerado como la lista de arriba. Pon cada etiqueta entre comillas dobles rectas ("). Dibuja los enlaces deducidos con flechas discontinuas.
6. Zonas de peligro: código que borra, migra, envía o paga; estado global compartido; todo lo importante que no tiene pruebas.
7. Dudas: cada suposición, cada llamada que no pudiste seguir y cada parte que no leíste.

Escribe cada ubicación como `ruta:línea`, entre acentos graves. No cites una línea que no hayas abierto. Marca cada afirmación con (leído) si abriste el código, (deducido) si sale de nombres, comentarios o documentación, o (desconocido). Cuando los comentarios o el README contradigan el código, dilo. No copies claves, contraseñas ni datos personales en el archivo.
```

En un proyecto grande, pide una carpeta o un camino cada vez. Un recorrido más corto es uno que puedes terminar de comprobar.

## Lo que deberías recibir

El backend de una tienda inventada:

````markdown
# Recorrido: shop-backend

## Qué hace

Recibe los pedidos de la tienda web, cobra en la tarjeta y envía el recibo por correo.

## Puntos de entrada

- `server.js:12` `start()`: arranca el servidor HTTP. (leído)
- `jobs/receipts.js:8` `run()`: envía por correo los recibos de los pedidos que aún no lo tienen. (leído)

## Módulos principales

| Ruta | Para qué sirve | Quién lo llama |
|---|---|---|
| `routes/orders.js` | Revisa la solicitud y llama al cobro | `server.js` (leído) |
| `services/checkout.js` | Calcula el carrito, cobra en la tarjeta, guarda el pedido | `routes/orders.js` (leído) |
| `db/orders.js` | Lee y escribe la tabla de pedidos | cobro, tarea de recibos (leído) |

## Un camino: hacer un pedido

1. `routes/orders.js:21` `createOrder()` revisa el cuerpo de la solicitud. (leído)
2. `services/checkout.js:14` `priceCart()` suma el total. (leído)
3. `services/checkout.js:40` `charge()` llama al proveedor de pagos. Una tarjeta rechazada recibe un 402. (leído)
4. `db/orders.js:9` `insertOrder()` guarda el pedido. (leído)
5. `jobs/receipts.js:8` `run()` lo recoge más tarde y envía el recibo. (deducido: ambos usan la columna `receipt_sent`, y no encontré ninguna llamada directa)

## Diagrama de flujo

```mermaid
flowchart TD
    S1["1. createOrder()<br/>routes/orders.js:21"] --> S2["2. priceCart()<br/>services/checkout.js:14"]
    S2 --> S3["3. charge()<br/>services/checkout.js:40"]
    S3 -->|"cobrado"| S4["4. insertOrder()<br/>db/orders.js:9"]
    S3 -->|"rechazado"| E["Devolver 402"]
    S4 -.->|"deducido"| S5["5. run()<br/>jobs/receipts.js:8"]
```

## Zonas de peligro

- `services/checkout.js:40`: cobra en la tarjeta antes de guardar el pedido. Si falla el guardado, el cliente ya pagó y no hay pedido. (leído)
- `jobs/receipts.js:8`: envía correos a clientes reales. (leído)
- No encontré pruebas de `services/checkout.js`. (leído)

## Dudas

- Qué ejecuta `jobs/receipts.js`, y cada cuánto. No hay crontab en el repositorio. (desconocido)
- No leí `admin/`. (desconocido)
````

![MarsDawn en una Mac con TOUR.md abierto: el código Markdown a la izquierda y el diagrama de flujo del pedido dibujado a la derecha.](https://marsdawn.southern-light.dev/assets/screens/tour-en-2360.png)

Sirve cualquier visor que dibuje Mermaid. En la Mac, MarsDawn puede mostrar el código fuente y el diagrama de flujo dibujado lado a lado (⌘2), y cuando un diagrama no se puede dibujar, la vista previa muestra [el mensaje de error de Mermaid](/es/mermaid-preview-mac/).

Una de las cosas que impiden dibujar un diagrama son los paréntesis en una etiqueta sin comillas: `A[createOrder()]` falla, `A["createOrder()"]` funciona. Para empezar tu propio diagrama de flujo, usa la [plantilla de diagrama de flujo](/es/templates/flowchart/).

## 2. Compruébalo contra el código

1. Con git: ejecuta `git status` otra vez. Lo único nuevo debería ser `TOUR.md`.
2. Lee primero «Dudas». Ahí es donde el mapa está en blanco.
3. Imprime cada línea que cita el recorrido (desde la raíz del proyecto, en una shell de Unix):

   ```sh
   grep -oE '`[^` ]+:[0-9]+`' TOUR.md | tr -d '`' | sort -u | while IFS=: read -r f n; do printf '%s:%s  %s\n' "$f" "$n" "$(sed -n "${n}p" "$f")"; done
   ```

   Un archivo que no existe, una línea en blanco o una línea que no cuadra con la afirmación significan que esa sección está sin comprobar. Haz que el agente la rehaga.
4. Recorre ese camino en el código, en orden. ¿Cada paso lleva de verdad al siguiente? ¿Faltan ramas o retornos de error? Busca quién más llama a la misma función: `grep -rn "priceCart" .`
5. Mira el diagrama de flujo. En cada flecha continua deberías poder señalar la línea que hace que ocurra el paso siguiente. Si no puedes, trátala como una suposición.
6. Cuando este camino se sostenga, pasa al siguiente punto de entrada. Cuando encuentres un error, haz que el agente corrija `TOUR.md`, para que la copia que conserves sea la corregida.

## 3. Detecta las suposiciones

«(leído)» es la etiqueta que pone el propio agente, no una prueba, así que revisa algunas de esas también. Mira con más cuidado cuando veas:

- Una línea citada que no contiene la función que nombra.
- Palabras como «probablemente», «seguramente», «normalmente» o «debería».
- Una descripción que solo repite el nombre: «`UserManager` gestiona usuarios».
- Una explicación muy redonda, pero sin número de línea.
- Llamadas que pasan por nombres de eventos, cadenas, reflexión o configuración. Pregunta: «¿Qué línea hace esta llamada?».

## Antes de cambiar nada

Cuando el recorrido coincida con el código, pide un plan antes de cualquier edición y [revisa el plan](/es/reviewing-agent-plans/) antes de que se ejecute.

## Siguiente

- Cómo leer lo que escribe tu agente: [Leer lo que te devuelve tu agente](/es/reading-agent-output/).
- Claude Code en la Mac: [Deja que el agente abra lo que escribió](/es/claude-code-markdown-viewer/).

## Más

- [MarsDawn](https://marsdawn.southern-light.dev/es/index.md): Revisa el Markdown, JSON y YAML de tu agente en tu Mac: vista previa en vivo, Mermaid, KaTeX, Vista Rápida y PDF. Pruébalo gratis y luego 9,99 USD una vez.
- [Funciones](https://marsdawn.southern-light.dev/es/features/index.md): Editor nativo para Mac de Markdown, JSON y YAML: vista previa, Mermaid, fórmulas, temas y páginas en PDF o impresas para reuniones y registros en papel.
- [Lo que escribes se queda en tu Mac](https://marsdawn.southern-light.dev/es/yours/index.md): MarsDawn no tiene cuenta, ni sincronización, ni nube. Tus documentos Markdown se quedan en tu Mac, en los archivos y carpetas que elijas.
- [Pruébalo gratis, paga una vez](https://marsdawn.southern-light.dev/es/pay-once/index.md): MarsDawn se descarga gratis. Prueba todo durante 14 días y desbloquéalo una sola vez por 9,99 USD. Sin suscripción y sin cuenta.
- [Imprimir y PDF](https://marsdawn.southern-light.dev/es/pdf/index.md): Previsualiza tu Markdown y luego imprímelo o guárdalo como PDF en tu Mac, con la disposición Documento, Guía o Folleto, con diagramas y código resaltado.
- [Una app para Mac](https://marsdawn.southern-light.dev/es/native/index.md): Un editor de Markdown que es una app de Mac de verdad: ventanas y pestañas nativas, guardado automático, historial de versiones, Vista Rápida en el Finder y un editor de texto que se comporta como en la Mac.
- [Lo que MarsDawn no hace](https://marsdawn.southern-light.dev/es/limits/index.md): Sin sincronización, sin edición en iPhone o iPad, sin plugins, sin cuentas. Temas, pero sin CSS personalizado. Lo que conviene saber antes de comprar.
- [Soporte](https://marsdawn.southern-light.dev/es/support/index.md): Ayuda con MarsDawn, el editor de Markdown para macOS.
- [Política de privacidad](https://marsdawn.southern-light.dev/es/privacy/index.md): MarsDawn no recopila datos por omisión. Las estadísticas de uso opcionales permanecen desactivadas hasta que des tu consentimiento, y tus documentos y tus ajustes se quedan en tus dispositivos.
- [Cómo abrir archivos .md en Mac](https://marsdawn.southern-light.dev/es/view-markdown-on-mac/index.md): Cómo abrir un archivo .md en una Mac: doble clic, app predeterminada, Vista Rápida en el Finder. Lee en MarsDawn, ya renderizados, los .md de un agente de IA.
- [Vista previa de Mermaid en Mac](https://marsdawn.southern-light.dev/es/mermaid-preview-mac/index.md): Diagramas Mermaid junto a tu Markdown en una Mac: vista previa en vivo, Vista Rápida y exportación a PDF. Un diagrama con errores muestra el error y la línea.
- [Fórmulas de Markdown en Mac](https://marsdawn.southern-light.dev/es/markdown-math-preview-mac/index.md): Escribe fórmulas en Markdown con $ y $$ y míralas dibujadas en tu Mac. Qué funciona, en qué se convierte \( \) y un prompt para tu agente.
- [Vista Rápida para Markdown](https://marsdawn.southern-light.dev/es/quicklook/index.md): Con MarsDawn, Vista Rápida renderiza Markdown en el Finder con la barra espaciadora: Mermaid, KaTeX y código resaltado. Sigue funcionando tras la prueba.
- [Copiar para IA](https://marsdawn.southern-light.dev/es/copy-for-ai/index.md): Copia el texto seleccionado con su ruta de archivo y números de línea, y pégalo en Claude Code o en cualquier agente. En tu Mac, sin IDE ni plugins.
- [Pasar de HackMD a tu Mac](https://marsdawn.southern-light.dev/es/from-hackmd/index.md): Descarga tus notas de HackMD como .md y léelas en MarsDawn en tu Mac. Cómo descargar todas las notas, partir de un repositorio de GitHub y conservar tus imágenes.
- [De Markdown a PDF](https://marsdawn.southern-light.dev/es/markdown-to-pdf/index.md): Convierte Markdown a PDF en Mac con la herramienta de línea de comandos gratuita marsdawn. Instálala con Homebrew y ejecuta un solo comando: tablas, matemáticas, Mermaid y código.
- [MarsDawn comparado: vista previa de VS Code, Obsidian, QLMarkdown, LynxOffice](https://marsdawn.southern-light.dev/es/vs/index.md): Para quien elige cómo leer y revisar Markdown en un Mac, a menudo lo que escribió un agente. Cada celda viene de las páginas del propio fabricante o de nuestra propia comprobación, todas del 16 de octubre de 2026, salvo la celda de PDF de MarsDawn, actualizada el 7 de noviembre de 2026; los productos cambian, así que una celda puede quedar desfasada. El precio de MarsDawn es el que rige a partir del 13 de enero de 2027. Si ves un error, escribe a la dirección que aparece en Soporte.
- [MacMD Viewer frente a MarsDawn](https://marsdawn.southern-light.dev/es/vs/macmd-viewer/index.md): MacMD Viewer es un visor de Markdown de solo lectura por 19,99 USD. MarsDawn edita con la vista previa al lado: 14 días gratis y luego 9,99 USD una sola vez.
- [El mejor visor de Markdown para Mac (2026)](https://marsdawn.southern-light.dev/es/best-markdown-viewer-mac/index.md): Ocho visores de Markdown para Mac comparados por precio, Mermaid, fórmulas, PDF, recarga en vivo, Vista Rápida y nativo o Electron, y para quién es cada uno.
- [Línea de comandos](https://marsdawn.southern-light.dev/es/cli/index.md): La herramienta de línea de comandos gratuita marsdawn para Mac: exporta Markdown a PDF desde una shell, un script o un agente LLM, con salida JSON. Se instala con Homebrew.
- [marsdawn para agentes](https://marsdawn.southern-light.dev/es/cli/agents/index.md): Una referencia para agentes de IA y scripts que llaman a marsdawn para convertir Markdown en PDF: comandos, salida JSON, esquemas, códigos de salida y requisitos.
- [Skill para agentes](https://marsdawn.southern-light.dev/es/cli/skill/index.md): Un archivo que tu agente de programación carga para abrir en MarsDawn el Markdown que escribió, para que lo revises, y para instalar marsdawn, exportar Markdown a PDF y leer el resultado JSON.
- [Servidor MCP](https://marsdawn.southern-light.dev/es/cli/mcp/index.md): marsdawn no tiene un modelo de IA propio, así que no importa qué agente escribió el Markdown. Llámalo desde la CLI, un archivo de skill o el servidor MCP marsdawn-mcp: los tres ejecutan la misma exportación.
- [Revisión que ahorra tokens](https://marsdawn.southern-light.dev/es/token-efficient-review/index.md): Una persona revisa la página renderizada en MarsDawn, y nunca se vuelve a leer en el contexto del agente. La llamada a la herramienta devuelve un resultado JSON compacto, no el contenido renderizado, así que llamarla también sale barato.
- [Ver Markdown en otras herramientas frente a MarsDawn](https://marsdawn.southern-light.dev/es/vs/markdown-preview-tools/index.md): Cómo se compara MarsDawn con leer Markdown en la vista previa integrada de VS Code, una extensión del navegador o la vista previa de archivos de Claude Desktop: qué renderiza cada uno y qué hace falta para abrir un archivo.
- [Temas](https://marsdawn.southern-light.dev/es/themes/index.md): Cuatro temas de vista previa integrados, en claro y oscuro, y una galería revisada que abres desde Ajustes en MarsDawn para Mac. Vista Rápida usa tu tema.
- [Crear un tema](https://marsdawn.southern-light.dev/es/themes/new/index.md): Elige colores y unas pocas opciones de estilo, míralos aplicados en vivo a un documento de ejemplo y envía tu tema como un issue de GitHub. Sin instalación, sin git.
- [Crea un tema con tu agente](https://marsdawn.southern-light.dev/es/themes/agents/index.md): Referencia de temas de MarsDawn para agentes de IA: cada campo de theme.json con tipo y rango, comprobación y renderizado por CLI, enlace de entrega y envío.
- [Galería de temas](https://marsdawn.southern-light.dev/es/themes/gallery/index.md): Explora temas de vista previa para MarsDawn revisados por el desarrollador, fíltralos por escenario y denuncia un problema. Crea el tuyo en el navegador.
- [Compartir los PDF exportados](https://marsdawn.southern-light.dev/es/sharing-exported-pdfs/index.md): Exporta a PDF el Markdown de un agente y entrégaselo a un colega que no lee Markdown y no va a instalar nada. Para abrirlo no hace falta sintaxis, ni app, ni cuenta.
- [Por qué lo que produce la IA todavía necesita un lector humano](https://marsdawn.southern-light.dev/es/reviewing-ai-output/index.md): El Markdown escrito por una IA tiene que entenderlo una persona, no creerlo a simple vista. MarsDawn pone la página renderizada junto al código fuente y dibuja diagramas Mermaid y fórmulas KaTeX, para que la estructura se lea de un vistazo.
- [Leer lo que te devuelve tu agente](https://marsdawn.southern-light.dev/es/reading-agent-output/index.md): Los agentes de IA entregan su trabajo en Markdown: planes, especificaciones, informes de avance. Qué dicen quienes construyen agentes sobre los puntos de control y los fallos, por qué ese resultado cuesta leerlo y una lista para revisar un plan en cinco minutos.
- [Transparencia de los agentes](https://marsdawn.southern-light.dev/es/agent-transparency/index.md): La guía de Anthropic para construir agentes pide transparencia: mostrar los pasos de planificación. Qué dice, qué no dice y por qué esos pasos suelen terminar en un archivo Markdown que alguien tiene que leer.
- [Revisar el plan de un agente](https://marsdawn.southern-light.dev/es/reviewing-agent-plans/index.md): Un método de seis pasos para revisar el plan que te entrega un agente de IA antes de que se ejecute, en unos cinco minutos y en cualquier editor, con un ejemplo detallado.
- [¿Demasiados .md de tu agente de IA? Qué leer primero](https://marsdawn.southern-light.dev/es/too-many-markdown-files/index.md): Un orden de lectura para los archivos .md que deja un agente en un día: lo que espera tu respuesta, lo que cambia código o datos, lo que se da por terminado y lo que puedes saltarte.
- [Patrones de diseño de agentes](https://marsdawn.southern-light.dev/es/agent-design-patterns/index.md): Reflexión, uso de herramientas, planificación y colaboración multiagente, tal como los describió Andrew Ng, y lo que cada uno suele entregarte para leer.
- [Cómo probamos](https://marsdawn.southern-light.dev/es/how-we-test/index.md): Una prueba pasaba en un Mac y fallaba en otro. El producto estaba bien; la prueba leía los colores de la pantalla. Cómo apilamos nuestras pruebas, y cuatro hábitos que puedes copiar.
- [Historial de cambios](https://marsdawn.southern-light.dev/es/changelog/index.md): Qué cambió en cada versión de la app MarsDawn y de la herramienta de línea de comandos gratuita marsdawn.
- [Hoja de ruta](https://marsdawn.southern-light.dev/es/roadmap/index.md): Lo que está en marcha y lo que viene para MarsDawn en Mac, iPhone y iPad, por versión. Sin fechas; las ideas sin planificar están marcadas.
- [Notas de lectura de la redacción](https://marsdawn.southern-light.dev/es/reading-notes/index.md): Seis notas breves sobre lo que argumentan de verdad las personas que construyen agentes de IA — Anthropic, Chip Huyen, Lilian Weng, Harrison Chase, LangChain y Andrew Ng — y qué significa cada una para quien tiene que leer lo que ese agente devuelve.
- [Notas de lectura: Anthropic](https://marsdawn.southern-light.dev/es/reading-notes/anthropic-building-effective-agents/index.md): La guía de Anthropic de diciembre de 2024 para quien construye agentes separa workflows de agentes y describe cinco patrones de workflow, incluido uno en el que una segunda llamada a un LLM revisa la primera. Qué significa eso para lo que aterriza en tu carpeta.
- [Notas de lectura: Chip Huyen](https://marsdawn.southern-light.dev/es/reading-notes/chip-huyen-agents/index.md): El ensayo «Agents» de Chip Huyen de enero de 2025 reparte las acciones de un agente en read-only y write. Por qué esa división es una forma rápida de ver, en un plan, la línea que merece una mirada más atenta antes de aprobar.
- [Notas de lectura: Lilian Weng](https://marsdawn.southern-light.dev/es/reading-notes/lilian-weng-llm-agents/index.md): La encuesta muy citada de Lilian Weng de 2023 describe un agente LLM como un cerebro más planificación, memoria y uso de herramientas. Qué suele dejarte cada parte para leer, y el límite que nombra en planes que no se ajustan a las sorpresas.
- [Notas de lectura: Harrison Chase](https://marsdawn.southern-light.dev/es/reading-notes/harrison-chase-what-is-an-agent/index.md): La definición de agente de Harrison Chase de 2024 y su espectro de comportamiento agentic, y su argumento a favor de la observabilidad a medida que un sistema avanza por él — leído desde quien lee el archivo que te devuelve.
- [Notas de lectura: LangChain (Jess Ou)](https://marsdawn.southern-light.dev/es/reading-notes/langchain-what-is-an-agent/index.md): El «What is an AI agent?» de LangChain de Jess Ou (2026) recoge la definición de 2024 de Harrison Chase y describe un pipeline para evaluar agentes automáticamente. Dónde ese pipeline todavía entrega un paso a una persona — y dónde no.
- [Notas de lectura: Andrew Ng](https://marsdawn.southern-light.dev/es/reading-notes/andrew-ng-design-patterns/index.md): A lo largo de cinco cartas en The Batch, Andrew Ng ordena reflexión, uso de herramientas, planificación y colaboración multiagente según lo fiables y predecibles que le parecen — y qué sugiere ese orden sobre con cuánto cuidado conviene comprobar la salida de cada uno.
- [Plantillas](https://marsdawn.southern-light.dev/es/templates/index.md): Plantillas de Markdown para los documentos que escribe un agente y lees tú: una especificación, un diagrama de flujo y una minuta de reunión, cada una con un prompt para tu agente.
- [Plantilla de especificación](https://marsdawn.southern-light.dev/es/templates/spec/index.md): Una plantilla de especificación en Markdown con requisitos, un diagrama de flujo Mermaid y criterios de aceptación. Tu agente la completa; tú la revisas en MarsDawn.
- [Plantilla de diagrama de flujo](https://marsdawn.southern-light.dev/es/templates/flowchart/index.md): Una plantilla de diagrama de flujo Mermaid en Markdown, con los pasos escritos debajo. Previsualízala en la Mac y expórtala a PDF.
- [Plantilla de minuta de reunión](https://marsdawn.southern-light.dev/es/templates/meeting-notes/index.md): Una plantilla de minuta de reunión en Markdown con decisiones y tareas, cada una con un responsable. Tu agente la redacta; tú la revisas en MarsDawn.
- [English](https://marsdawn.southern-light.dev/understand-legacy-codebase/index.md): Before your AI agent touches old code, have it write a tour in Markdown with a Mermaid flowchart. A prompt to copy, a sample, and how to check it.
- [繁體中文](https://marsdawn.southern-light.dev/zh-hant/understand-legacy-codebase/index.md): 讓 agent 改舊專案之前，先叫它寫一份 Markdown 導覽和 Mermaid 流程圖。附可直接複製的提示詞、範例導覽，以及怎麼抓出猜的和寫錯的地方。
- [简体中文](https://marsdawn.southern-light.dev/zh-hans/understand-legacy-codebase/index.md): 让代理改旧项目之前，先叫它写一份 Markdown 导览和 Mermaid 流程图。附可直接复制的提示词、范例导览，以及怎么抓出猜的和写错的地方。
- [日本語](https://marsdawn.southern-light.dev/ja/understand-legacy-codebase/index.md): AI エージェントに古いコードを触らせる前に、Mermaid フローチャートつきの案内書を Markdown で書かせる。コピーできるプロンプト、サンプル、確かめ方も。
- [Deutsch](https://marsdawn.southern-light.dev/de/understand-legacy-codebase/index.md): Bevor dein KI-Agent alten Code anfasst, lass ihn eine Tour in Markdown mit Mermaid-Flussdiagramm schreiben. Prompt zum Kopieren, Beispiel und Prüfweg.
- [Français](https://marsdawn.southern-light.dev/fr/understand-legacy-codebase/index.md): Avant que votre agent IA ne touche à l’ancien code, faites-lui écrire une visite guidée en Markdown avec un organigramme Mermaid. Prompt, exemple, vérification.
- [한국어](https://marsdawn.southern-light.dev/ko/understand-legacy-codebase/index.md): 에이전트가 오래된 코드를 건드리기 전에, Mermaid 순서도를 담은 Markdown 안내서부터 쓰게 하세요. 복사해 쓰는 프롬프트, 예시, 확인하는 방법을 담았습니다.
