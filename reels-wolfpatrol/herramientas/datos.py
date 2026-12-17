# -*- coding: utf-8 -*-
"""Contenido de los 20 reels de @wolfpatrolchile. Fuente unica: de aqui se genera reels.json, guiones y hojas."""

MARCA = {
    "nombre": "WOLF PATROL",
    "web": "wolfpatrol.cl",
    "lema": "La manada se cuida",
    "mascota": "Sandi (la sandia-maniqui de las pruebas)",
    "colores": {
        "c": "#15181C", "n": "#FF6A13", "a": "#FFC400",
        "r": "#D7261E", "v": "#1E8E3E", "p": "#7B3FBF", "b": "#FFFFFF",
    },
    "fuente": "Impact",
}

DESCARGO_SALUD = "No reemplaza la atencion medica. SAMU 131."


def S(dur, voz, texto, sub="", ic="", an="zi", bg="c", a=(), sfx=""):
    return {"dur": dur, "voz": voz, "texto": texto, "sub": sub, "icono": ic,
            "anim": an, "fondo": bg, "assets": list(a), "sfx": sfx}


def H(tipo, verbal, pantalla, visual):
    return {"tipo": tipo, "verbal": verbal, "pantalla": pantalla, "visual": visual}


REELS = []


def R(**kw):
    REELS.append(kw)


# ---------------------------------------------------------------- 01
R(num=1, slug="golpe-de-calor-senales", tema="Golpe de calor: las senales", serie="Calor en faena",
  objetivo="Compartidos (sends)", cta="Mándaselo a tu cuadrilla.", urgencia="Hacerlo YA: alerta de calor DMC hasta el 17-dic y verano sobre lo normal.",
  hooks=[
    H("Pregunta al dolor", "¿Tu compañero dejó de sudar y está rojo? No es cansancio.", "DEJÓ DE SUDAR", "Plano cerrado a un casco bajo el sol; texto golpea en el segundo 0."),
    H("Curiosidad", "Lo más peligroso del calor no es la sed.", "NO ES LA SED", "Termómetro grande subiendo en pantalla."),
    H("Lista / número", "3 señales de golpe de calor que casi nadie ve.", "3 SEÑALES", "Tres iconos de alerta que aparecen de a uno."),
    H("Error común", "Si está confundido, no le des agua. Esto sí.", "NO LE DES AGUA", "Mano rechazando un vaso, corte seco."),
    H("Visual / acción", "(sin voz) Sirena + texto: si no suda, llama al 131.", "SI NO SUDA: 131", "Pantalla roja parpadeando 2 veces."),
  ],
  escenas=[
    S(2.4, "¿Tu compañero dejó de sudar y está rojo? No es cansancio.", "DEJÓ DE SUDAR", "y está rojo", "alerta", "punch", "r", ["foto:trabajador con casco bajo sol fuerte (contrapicado)"], "sirena"),
    S(2.4, "Es golpe de calor. Cada minuto cuenta.", "ES GOLPE DE CALOR", "cada minuto cuenta", "reloj", "zi", "c", [], "golpe"),
    S(2.4, "Uno: piel roja y caliente.", "1 · PIEL ROJA Y CALIENTE", "", "sol", "zi", "n", ["foto:cara/cuello enrojecido (o ilustración)"], "whoosh"),
    S(2.4, "Dos: confusión y pulso acelerado.", "2 · CONFUSIÓN Y PULSO RÁPIDO", "", "alerta", "pl", "c", [], "whoosh"),
    S(2.2, "Ahora lo importante: los primeros segundos.", "LO IMPORTANTE", "primeros segundos", "reloj", "punch", "a", [], "ding"),
    S(2.2, "Uno: llama al SAMU, el 131.", "1 · LLAMA AL 131", "SAMU", "alerta", "zi", "r", [], "whoosh"),
    S(2.6, "Dos: a la sombra, y piel mojada con agua fresca.", "2 · SOMBRA + AGUA FRESCA EN LA PIEL", "", "gota", "pr", "c", ["clip:alguien mojando brazo/cuello con agua (opcional)"], "whoosh"),
    S(2.6, "Tres: no lo dejes solo. Confundido o vomitando: nada de líquidos.", "3 · NO LO DEJES SOLO", "confundido o vomita: no beber", "check", "zi", "c", [], "whoosh"),
    S(2.6, "Mándaselo a tu cuadrilla. La manada se cuida.", "MÁNDASELO A TU CUADRILLA", "No reemplaza la atención médica · SAMU 131", "", "fix", "n", [], "ding"),
  ],
  caption="Dejó de sudar y está rojo: no es cansancio. 🚨 Guarda las 3 señales y mándaselas a tu cuadrilla. 🐺\nFuente: ISL, campaña verano 2025–2026 [VERIFICAR vigencia]. No reemplaza la atención médica. SAMU 131.",
  hashtags="#golpedecalor #calorextremo #primerosauxilios #seguridadlaboral #WolfPatrol",
  portada="DEJÓ DE SUDAR", variante="Ángulo B: arrancar con la acción (alguien se desploma en sombra) y revelar al final el texto 'si no suda: 131'.",
  verificar=["Fuente ISL verano 2025-2026 (viene de tu reel anterior)."])

# ---------------------------------------------------------------- 02
R(num=2, slug="lo-que-tu-empresa-debe-darte-con-calor", tema="Lo que tu empresa DEBE darte con calor", serie="Tus derechos en faena",
  objetivo="Compartidos (sends)", cta="Mándaselo a tu jefe.", urgencia="Hacerlo YA (calor).",
  hooks=[
    H("Contradicción", "Si tu jefe no te dio esto, no te está cumpliendo.", "SI NO TE LO DIERON…", "Lista con 4 casillas vacías."),
    H("Lista / número", "4 cosas que tu empresa debe darte con calor.", "4 COSAS OBLIGATORIAS", "Números 1-4 cayendo."),
    H("Resultado concreto", "Multas de 3 a 60 UTM por no cumplir esto.", "MULTA 3–60 UTM", "Cifra grande en rojo."),
    H("Pregunta al dolor", "¿Te pasaron bloqueador este verano?", "¿TE PASARON BLOQUEADOR?", "Tubo de bloqueador, mano vacía."),
    H("Curiosidad", "Lo que nadie te cuenta del calor en la pega.", "LO QUE NADIE TE DICE", "Cortina que se abre."),
  ],
  escenas=[
    S(2.4, "Si tu jefe no te dio esto, no te está cumpliendo.", "SI NO TE LO DIERON…", "no te están cumpliendo", "cruz", "punch", "r", [], "golpe"),
    S(2.4, "Con calor extremo, protegerte es obligación, no favor.", "ES OBLIGACIÓN, NO FAVOR", "", "check", "zi", "c", [], "whoosh"),
    S(2.6, "Uno: bloqueador, factor 30 o más. En construcción, 50.", "1 · BLOQUEADOR FPS 30+", "50+ en construcción y agricultura", "sol", "pl", "n", ["foto:bloqueador FPS 50+ (catálogo)"], "whoosh"),
    S(2.2, "Dos: lentes con filtro UV.", "2 · LENTES CON FILTRO UV", "", "check", "pr", "c", ["foto:lente de seguridad Spy Flex Plus (catálogo)"], "whoosh"),
    S(2.4, "Tres: legionario que cubra nuca y cuello.", "3 · LEGIONARIO", "nuca y cuello cubiertos", "check", "zi", "c", ["foto:casco con legionario / jockey legionario (catálogo)"], "whoosh"),
    S(2.4, "Cuatro: agua fresca, sombra y pausas.", "4 · AGUA FRESCA, SOMBRA Y PAUSAS", "", "gota", "zo", "c", [], "whoosh"),
    S(2.6, "Si no cumplen: multa de 3 a 60 UTM.", "MULTA: 3 A 60 UTM", "según tamaño de empresa · Fuente: DT [VERIFICAR vigencia]", "alerta", "punch", "r", [], "golpe"),
    S(2.4, "Mándaselo a tu jefe. La manada se cuida.", "MÁNDASELO A TU JEFE", "wolfpatrol.cl · equipamos cuadrillas", "", "fix", "n", [], "ding"),
  ],
  caption="Con calor extremo, esto lo debe entregar tu empresa. ☀️ Si te falta algo, mándaselo a tu jefe. 🐺\nFuente: Dirección del Trabajo [VERIFICAR vigencia y montos antes de publicar].",
  hashtags="#calorextremo #derechoslaborales #seguridadlaboral #EPP #WolfPatrol",
  portada="SI NO TE LO DIERON…", variante="Ángulo B: formato 'tick de lista' con casillas que se marcan en rojo (falta) o verde (cumple).",
  verificar=["Montos de multa 3-60 UTM y art. 184 Código del Trabajo (viene de tu reel y de la DT).", "FPS 30+/50+, pausas cada 45 min: confirmar contra la norma vigente."])

# ---------------------------------------------------------------- 03
R(num=3, slug="checklist-jefe-de-cuadrilla-calor", tema="Checklist del jefe de cuadrilla antes de partir con calor", serie="Calor en faena",
  objetivo="Guardados (saves)", cta="Guárdalo.", urgencia="Hacerlo YA (calor).",
  hooks=[
    H("Visual / acción", "Antes de partir, el jefe de cuadrilla mira 4 cosas.", "4 COSAS ANTES DE PARTIR", "Cuatro casillas, una se marca cada 2 s."),
    H("Error común", "El error que parte la jornada mal: no revisar el agua.", "ERROR Nº1 EN VERANO", "Bidón vacío."),
    H("Pregunta al dolor", "¿Tu cuadrilla parte sin revisar esto?", "¿PARTEN SIN REVISAR?", "Camioneta saliendo."),
    H("Lista / número", "4 chequeos de 1 minuto contra el calor.", "4 CHEQUEOS · 1 MINUTO", "Cronómetro 0:60."),
    H("Contradicción", "No es el calor: es partir sin plan.", "SIN PLAN, SIN PEGA SEGURA", "Corte seco."),
  ],
  escenas=[
    S(2.4, "Antes de partir con calor, el jefe de cuadrilla revisa cuatro cosas.", "4 COSAS ANTES DE PARTIR", "", "reloj", "punch", "a", ["foto:cuadrilla reunida antes del turno (o catálogo)"], "golpe"),
    S(2.4, "Uno: agua fresca para todos, no solo para él.", "1 · AGUA FRESCA PARA TODOS", "", "gota", "zi", "c", [], "ding"),
    S(2.4, "Dos: sombra armada donde van a descansar.", "2 · SOMBRA LISTA", "toldo, techo o árbol", "sol", "pl", "c", [], "ding"),
    S(2.4, "Tres: pausas y las tareas pesadas, repartidas.", "3 · PAUSAS Y ROTACIÓN", "tareas pesadas repartidas", "reloj", "pr", "c", [], "ding"),
    S(2.4, "Cuatro: nadie trabaja solo y todos conocen las señales.", "4 · NADIE SOLO", "todos saben las señales de alerta", "alerta", "zi", "c", [], "ding"),
    S(2.2, "Un minuto de chequeo evita un día de urgencia.", "1 MINUTO EVITA UNA URGENCIA", "", "check", "punch", "v", [], "golpe"),
    S(2.4, "Guárdalo para tu próxima salida. La manada se cuida.", "GUÁRDALO", "para tu próxima salida", "", "fix", "n", [], "ding"),
  ],
  caption="4 chequeos de 1 minuto antes de partir con calor. ☀️🐺 Guárdalo para tu próxima salida.",
  hashtags="#calorextremo #jefedecuadrilla #prevencionderiesgos #faena #WolfPatrol",
  portada="4 COSAS ANTES DE PARTIR", variante="Ángulo B: el jefe 'desde su camioneta' hablando a cámara, checklist superpuesta.",
  verificar=["Contrastar con el protocolo de la CChC de altas temperaturas si quieres citarlo."])

# ---------------------------------------------------------------- 04
R(num=4, slug="probamos-casco-vs-perno", tema="Probamos: casco contra perno (con Sandi)", serie="Probamos",
  objetivo="Seguidores (la serie se sigue)", cta="Síguenos para ver más pruebas.", urgencia="Cualquier fecha.",
  hooks=[
    H("Visual / acción", "(perno cae) ¿Qué le pasa a Sandi sin casco?", "SANDI SIN CASCO", "Segundo 0: perno cayendo hacia Sandi en cámara lenta."),
    H("Curiosidad", "Soltamos un perno desde el andamio. Mira el final.", "MIRA EL FINAL", "Perno colgando de la mano."),
    H("Resultado concreto", "Mismo perno, misma altura. Dos finales.", "MISMO PERNO, 2 FINALES", "Pantalla dividida."),
    H("Pregunta al dolor", "¿Seguro que no necesitas el casco para 'una cosita rápida'?", "¿SOLO UN MOMENTO?", "Sandi sin casco."),
    H("Error común", "Sacarte el casco 'un ratito' es el error más caro.", "NO TE LO SAQUES", "Mano quitando el casco."),
  ],
  escenas=[
    S(2.2, "¿Qué le pasa a Sandi si cae un perno y no tiene casco?", "SANDI SIN CASCO", "", "alerta", "punch", "r", ["clip:perno cayendo sobre sandía SIN casco, cámara lenta", "foto:Sandi sin casco (plano medio)"], "golpe"),
    S(2.4, "Mira.", "MIRA", "", "", "fix", "c", ["clip:impacto del perno en la sandía sin casco"], "impacto"),
    S(2.2, "Ahora, Sandi con casco.", "AHORA, CON CASCO", "mismo perno · misma altura", "check", "zi", "a", ["foto:Sandi con casco certificado"], "whoosh"),
    S(2.4, "El casco absorbe y reparte el golpe.", "EL CASCO REPARTE EL GOLPE", "", "check", "zi", "c", ["clip:impacto del perno sobre Sandi con casco"], "impacto"),
    S(2.4, "Y si el casco ya tiene grietas, ya no protege igual.", "¿CON GRIETAS? YA NO PROTEGE IGUAL", "", "cruz", "pl", "r", ["foto:casco con grieta (primer plano)"], "golpe"),
    S(2.2, "Prueba controlada. No lo repitas con personas.", "PRUEBA CONTROLADA", "no la repitas con personas", "alerta", "fix", "c", [], ""),
    S(2.6, "Seguimos probando EPP con Sandi. Síguenos para no perdértelo.", "SEGUIMOS PROBANDO", "Síguenos · La manada se cuida", "", "fix", "n", [], "ding"),
  ],
  caption="Mismo perno, misma altura. Sandi sin casco vs. con casco. 🍉⛑️ Seguimos probando EPP con Sandi: síguenos para no perdértelo. 🐺\nPrueba controlada, no la repitas con personas.",
  hashtags="#probamos #casco #EPP #seguridadlaboral #WolfPatrol",
  portada="SANDI SIN CASCO", variante="Ángulo B: arrancar con el resultado ya hecho (sandía rota) y retroceder 'cómo llegamos acá'.",
  verificar=["Filmar la prueba con supervisión. Requiere clips reales (perno + sandía, con y sin casco)."])

# ---------------------------------------------------------------- 05
R(num=5, slug="cuando-se-cambia-un-casco", tema="¿Cuándo se cambia un casco?", serie="Revisa tu EPP",
  objetivo="Compartidos (sends)", cta="Mándaselo al que usa el casco hace años.", urgencia="Cualquier fecha (es variante de tu reel top: 1.207 vistas).",
  hooks=[
    H("Pregunta al dolor", "¿Tu casco aguanta un golpe más?", "¿AGUANTA UN GOLPE MÁS?", "Casco girando en mano."),
    H("Error común", "El error de usar el mismo casco 'hasta que se rompa'.", "NO ESPERES QUE SE ROMPA", "Casco con grieta."),
    H("Lista / número", "4 señales de que tu casco ya no sirve.", "4 SEÑALES", "Cuatro marcas apareciendo."),
    H("Contradicción", "Que se vea bien no significa que proteja.", "SE VE BIEN ≠ PROTEGE", "Casco impecable con signo ≠."),
    H("Curiosidad", "Tu casco tiene una fecha grabada. ¿La has visto?", "LA FECHA DE TU CASCO", "Dedo señalando la fecha interior."),
  ],
  escenas=[
    S(2.2, "¿Tu casco aguanta un golpe más?", "¿AGUANTA UN GOLPE MÁS?", "", "alerta", "punch", "a", ["foto:casco en mano, fondo faena"], "golpe"),
    S(2.4, "Cámbialo si tiene grietas.", "1 · GRIETAS", "", "cruz", "zi", "r", ["foto:casco con grieta (primer plano)"], "whoosh"),
    S(2.4, "Cámbialo si los bordes están rotos.", "2 · BORDES ROTOS", "", "cruz", "pl", "r", ["foto:borde del casco astillado"], "whoosh"),
    S(2.4, "Cámbialo si las correas están gastadas o no ajustan.", "3 · CORREAS GASTADAS", "", "cruz", "pr", "r", ["foto:arnés interior del casco gastado"], "whoosh"),
    S(2.6, "Y si recibió un golpe fuerte, cámbialo aunque se vea bien.", "4 · GOLPE FUERTE", "aunque se vea bien", "cruz", "zi", "r", [], "golpe"),
    S(2.6, "Mira la fecha de fabricación grabada y el plazo que indica el fabricante.", "REVISA LA FECHA", "de fabricación · plazo del fabricante", "reloj", "zo", "c", ["foto:fecha grabada en el interior del casco"], "ding"),
    S(2.4, "Mándaselo al que usa el mismo casco hace años.", "MÁNDASELO AL DEL CASCO VIEJO", "La manada se cuida · wolfpatrol.cl", "", "fix", "n", [], "ding"),
  ],
  caption="¿Tu casco aguanta un golpe más? Revísalo antes de cada turno. ⛑️ Mándaselo al compañero que usa el mismo hace años. 🐺",
  hashtags="#casco #EPP #seguridadlaboral #prevencionderiesgos #WolfPatrol",
  portada="¿AGUANTA OTRO GOLPE?", variante="Ángulo B: 'test de 10 segundos' con cronómetro en pantalla.",
  verificar=["Plazo de vida útil: depende del fabricante y modelo; no dar un número sin confirmarlo con la ficha del producto."])

# ---------------------------------------------------------------- 06
R(num=6, slug="pov-primer-dia-epp-prestado", tema="POV: tu primer día en faena con EPP prestado", serie="POV faena",
  objetivo="Comentarios + compartidos", cta="Cuéntanos cuál te tocó a ti en comentarios.", urgencia="Cualquier fecha.",
  hooks=[
    H("Visual / acción", "POV: tu primer día y te pasan el EPP del turno anterior.", "POV: EPP PRESTADO", "Cámara subjetiva recibiendo el casco."),
    H("Pregunta al dolor", "¿Te tocó casco sudado y lentes rayados?", "¿CASCO SUDADO Y LENTES RAYADOS?", "Lentes con rayas, primer plano."),
    H("Lista / número", "4 cosas que te pasan el primer día.", "4 COSAS DEL PRIMER DÍA", "Cuatro objetos sobre una mesa."),
    H("Curiosidad", "Lo que nadie te dice de tu primer día en faena.", "TU PRIMER DÍA", "Portón abriéndose."),
    H("Contradicción", "El EPP 'es lo que hay' no es un EPP.", "'ES LO QUE HAY' NO SIRVE", "Mano devolviendo un guante roto."),
  ],
  escenas=[
    S(2.2, "POV: es tu primer día y te pasan el equipo del turno anterior.", "POV: PRIMER DÍA", "te pasan el EPP del turno anterior", "alerta", "punch", "a", ["clip:cámara subjetiva recibiendo EPP usado"], "whoosh"),
    S(2.2, "El casco, todavía sudado.", "EL CASCO… SUDADO", "", "cruz", "zi", "c", ["foto:casco sucio/usado"], "whoosh"),
    S(2.2, "Los lentes, rayados.", "LOS LENTES… RAYADOS", "", "cruz", "pl", "c", ["foto:lentes rayados primer plano"], "whoosh"),
    S(2.2, "Los guantes, rotos.", "LOS GUANTES… ROTOS", "", "cruz", "pr", "c", ["foto:guantes con roto"], "whoosh"),
    S(2.2, "Y los zapatos, talla 40 porque es lo que hay.", "ZAPATOS TALLA 40 «LO QUE HAY»", "", "cruz", "zi", "r", ["foto:zapatos grandes en pies"], "golpe"),
    S(2.6, "Tu equipo tiene que ser tuyo, estar en buen estado y calzar bien.", "TU EPP: TUYO, BUENO Y QUE CALCE", "", "check", "punch", "v", [], "ding"),
    S(2.6, "Cuéntanos cuál te tocó a ti. La manada se cuida.", "¿CUÁL TE TOCÓ A TI?", "Cuéntalo en comentarios · Historia ilustrativa", "", "fix", "n", [], "ding"),
  ],
  caption="¿Cuál te tocó a ti? 🐺 Cuéntalo en los comentarios. Historia ilustrativa.",
  hashtags="#POV #faena #EPP #seguridadlaboral #WolfPatrol",
  portada="POV: EPP PRESTADO", variante="Ángulo B: versión humor con un actor que reacciona a cada objeto.",
  verificar=["Es una escena actuada: mantener la leyenda 'Historia ilustrativa'."])

# ---------------------------------------------------------------- 07
R(num=7, slug="el-companero-que-se-saca-todo", tema="El compañero que se saca los tapones, la máscara y los lentes", serie="El compañero",
  objetivo="Compartidos (sends)", cta="Mándaselo al compañero que lo hace.", urgencia="Cualquier fecha.",
  hooks=[
    H("Pregunta al dolor", "¿Hay uno en tu cuadrilla que se saca todo 'un ratito'?", "EL QUE SE SACA TODO", "Mano quitando tapones."),
    H("Error común", "Ese 'ratito' sin protección es el que te pasa la cuenta.", "ESE RATITO TE LA COBRA", "Cronómetro de 1 s."),
    H("Lista / número", "3 cosas que se sacan 'solo un segundo'.", "3 COSAS «UN SEGUNDO»", "Tres iconos."),
    H("Curiosidad", "El zumbido en el oído no avisa.", "EL ZUMBIDO NO AVISA", "Onda de sonido."),
    H("Contradicción", "Si te lo sacas para conversar, ya no lo usas.", "SIN EPP NO HAY EPP", "Corte seco."),
  ],
  escenas=[
    S(2.4, "¿Hay uno en tu cuadrilla que se saca todo «un ratito»?", "EL QUE SE SACA TODO", "«solo un ratito»", "alerta", "punch", "a", ["clip:compañero sacándose los tapones (actuado)"], "whoosh"),
    S(2.2, "Se saca los tapones.", "SE SACA LOS TAPONES", "", "cruz", "zi", "c", ["foto:tapones de oído en mano"], "whoosh"),
    S(2.2, "Se baja la máscara.", "SE BAJA LA MÁSCARA", "", "cruz", "pl", "c", ["foto:respirador full face bajado al cuello"], "whoosh"),
    S(2.2, "Se saca los lentes para medir.", "SE SACA LOS LENTES", "", "cruz", "pr", "c", ["foto:lentes en la frente"], "whoosh"),
    S(2.8, "Ese ratito se paga: oído, pulmones, ojos.", "ESE RATITO SE PAGA", "", "alerta", "punch", "r", [], "golpe"),
    S(2.6, "Pausa, aléjate del ruido o del polvo, y ahí hablas.", "PAUSA, ALÉJATE Y ENTONCES HABLAS", "", "check", "zi", "v", [], "ding"),
    S(2.4, "Mándaselo al compañero que lo hace. La manada se cuida.", "MÁNDASELO A ESE COMPAÑERO", "Historia ilustrativa", "", "fix", "n", [], "ding"),
  ],
  caption="Hay uno en cada cuadrilla. 🐺 Mándaselo al compañero que se saca todo «un ratito». Historia ilustrativa.",
  hashtags="#seguridadlaboral #EPP #faena #proteccionauditiva #WolfPatrol",
  portada="EL QUE SE SACA TODO", variante="Ángulo B: versión de un solo plano largo con el 'compañero' mirando a cámara.",
  verificar=[])

# ---------------------------------------------------------------- 08
R(num=8, slug="5-epp-mal-puestos", tema="5 EPP mal puestos", serie="Revisa tu EPP",
  objetivo="Guardados (saves)", cta="Guárdalo y revisa el tuyo.", urgencia="Cualquier fecha.",
  hooks=[
    H("Error común", "El error que arruina tu EPP: ponértelo mal.", "5 EPP MAL PUESTOS", "Cinco tarjetas con ✗."),
    H("Pregunta al dolor", "¿Tus tapones zumban? Están mal puestos.", "¿TUS TAPONES ZUMBAN?", "Tapón en dedos."),
    H("Lista / número", "5 EPP que casi todos usan mal.", "5 USADOS MAL", "Cinco números."),
    H("Contradicción", "Tener EPP no es estar protegido.", "TENER ≠ ESTAR PROTEGIDO", "Casco puesto al revés."),
    H("Visual / acción", "(gesto) Lentes en la frente. Casco ladeado. Arnés flojo.", "¿VES EL ERROR?", "Foto con 3 errores."),
  ],
  escenas=[
    S(2.4, "Tener EPP no es estar protegido. Cinco que casi todos usan mal.", "5 EPP MAL PUESTOS", "", "alerta", "punch", "r", ["foto:collage de 5 EPP"], "golpe"),
    S(2.4, "Uno: tapones a medias. Si zumban, no sellan.", "1 · TAPONES A MEDIAS", "si zumban, no sellan", "cruz", "zi", "c", ["foto:tapón mal puesto vs bien puesto"], "ding"),
    S(2.4, "Dos: lentes en la frente. Ahí no protegen.", "2 · LENTES EN LA FRENTE", "", "cruz", "pl", "c", ["foto:lentes en la frente"], "ding"),
    S(2.4, "Tres: casco ladeado o con la correa suelta.", "3 · CASCO LADEADO", "correa suelta", "cruz", "pr", "c", ["foto:casco ladeado"], "ding"),
    S(2.4, "Cuatro: arnés flojo. Un arnés flojo no sujeta bien.", "4 · ARNÉS FLOJO", "", "cruz", "zi", "c", ["foto:arnés flojo en torso"], "ding"),
    S(2.4, "Cinco: guante equivocado para el riesgo.", "5 · GUANTE EQUIVOCADO", "para el riesgo del trabajo", "cruz", "zo", "c", ["foto:guante de tela en trabajo de corte"], "ding"),
    S(2.4, "Guárdalo y revisa el tuyo antes de partir.", "GUÁRDALO Y REVISA EL TUYO", "La manada se cuida", "", "fix", "n", [], "ding"),
  ],
  caption="¿Cuál de los 5 estás usando mal? 🐺 Guárdalo y revísalo antes del próximo turno.",
  hashtags="#EPP #seguridadlaboral #prevencionderiesgos #faena #WolfPatrol",
  portada="5 EPP MAL PUESTOS", variante="Ángulo B: cada error con un 'antes (mal) / después (bien)' lado a lado.",
  verificar=["Los pasos exactos de ajuste dependen del modelo: usar la ficha del fabricante."])

# ---------------------------------------------------------------- 09
R(num=9, slug="encuentra-los-3-errores", tema="Encuentra los 3 errores en esta foto de faena", serie="Encuentra el error",
  objetivo="Comentarios (comments)", cta="Responde cuántos viste en comentarios.", urgencia="Cualquier fecha.",
  hooks=[
    H("Visual / acción", "(foto fija + cuenta atrás) Tienes 5 segundos.", "5 SEGUNDOS", "Foto con cuenta atrás."),
    H("Pregunta al dolor", "¿Cuántos errores ves en esta foto?", "¿CUÁNTOS ERRORES VES?", "Foto de faena."),
    H("Resultado concreto", "Hay 3 errores escondidos. ¿Los encuentras todos?", "HAY 3 ERRORES", "Foto con tres círculos ocultos."),
    H("Contradicción", "Parece una faena normal. No lo es.", "PARECE NORMAL…", "Foto en zoom lento."),
    H("Curiosidad", "El tercer error es el más peligroso.", "EL TERCERO ES EL PEOR", "Zoom a un detalle."),
  ],
  escenas=[
    S(2.4, "¿Cuántos errores de seguridad ves en esta foto? Tienes cinco segundos.", "¿CUÁNTOS ERRORES VES?", "tienes 5 segundos", "reloj", "punch", "a", ["foto:escena de faena montada con 3 errores (lentes en la frente, arnés flojo, sin guantes)"], "ding"),
    S(5.0, "Tres, dos, uno…", "5 · 4 · 3 · 2 · 1", "", "reloj", "zi", "c", ["foto:la misma foto con cuenta atrás"], "tictac"),
    S(2.4, "Error uno: lentes en la frente.", "1 · LENTES EN LA FRENTE", "", "cruz", "zi", "r", ["foto:detalle de lentes en la frente (círculo rojo)"], "golpe"),
    S(2.4, "Error dos: arnés flojo.", "2 · ARNÉS FLOJO", "", "cruz", "pl", "r", ["foto:detalle del arnés (círculo rojo)"], "golpe"),
    S(2.4, "Error tres: la mano sin guante.", "3 · SIN GUANTES", "", "cruz", "pr", "r", ["foto:detalle de la mano (círculo rojo)"], "golpe"),
    S(2.8, "¿Viste los tres? Dime cuántos encontraste en los comentarios.", "¿CUÁNTOS VISTE?", "Respóndelo en comentarios · La manada se cuida", "", "fix", "n", [], "ding"),
  ],
  caption="¿Cuántos errores viste? 👀 Responde con un número en los comentarios. 🐺",
  hashtags="#encuentraelerror #seguridadlaboral #EPP #faena #WolfPatrol",
  portada="¿CUÁNTOS ERRORES VES?", variante="Ángulo B: dos fotos lado a lado, solo una está bien.",
  verificar=["Necesitas una foto montada con 3 errores visibles."])

# ---------------------------------------------------------------- 10
R(num=10, slug="mito-o-verdad-epp", tema="Mito o verdad: EPP", serie="Mito o verdad",
  objetivo="Seguidores (serie)", cta="Síguenos para más mitos.", urgencia="Cualquier fecha.",
  hooks=[
    H("Contradicción", "«Si no duele, no daña.» MITO.", "MITO O VERDAD", "Sello MITO rojo."),
    H("Pregunta al dolor", "¿Tus lentes de sol sirven como lentes de seguridad?", "¿LENTES DE SOL = SEGURIDAD?", "Lentes de sol en mano."),
    H("Lista / número", "3 mitos de seguridad que todavía creen en faena.", "3 MITOS", "Tres sellos."),
    H("Curiosidad", "Lo del casco golpeado que 'se ve bien'… ¿verdad?", "¿VERDAD O MITO?", "Casco intacto."),
    H("Error común", "Creer estos 3 mitos te deja sin protección.", "3 MITOS PELIGROSOS", "Tres cruces."),
  ],
  escenas=[
    S(2.2, "Mito o verdad: tres mitos de seguridad.", "MITO O VERDAD", "3 mitos de faena", "alerta", "punch", "a", [], "golpe"),
    S(2.4, "Uno: «Si el ruido no duele, no daña.»", "«SI NO DUELE, NO DAÑA»", "el ruido", "reloj", "zi", "c", [], "whoosh"),
    S(2.2, "Mito. El oído se daña sin dolor.", "MITO", "el oído se daña sin dolor", "cruz", "punch", "r", [], "golpe"),
    S(2.4, "Dos: «Mis lentes de sol sirven como lentes de seguridad.»", "«LENTES DE SOL = SEGURIDAD»", "", "sol", "pl", "c", ["foto:lentes de sol vs lentes de seguridad"], "whoosh"),
    S(2.2, "Mito. No están hechos para soportar impactos.", "MITO", "no están hechos para impactos", "cruz", "punch", "r", [], "golpe"),
    S(2.4, "Tres: «Mi casco se ve bien, lo sigo usando.»", "«SE VE BIEN, LO SIGO USANDO»", "casco tras golpe fuerte", "alerta", "pr", "c", ["foto:casco intacto con golpe previo"], "whoosh"),
    S(2.2, "Mito. Se cambia aunque no se vea el daño.", "MITO", "se cambia aunque no se vea", "cruz", "punch", "r", [], "golpe"),
    S(2.6, "Síguenos para más mitos. La manada se cuida.", "SÍGUENOS: MÁS MITOS", "", "", "fix", "n", [], "ding"),
  ],
  caption="3 mitos que todavía se creen en faena. 🐺 Síguenos para más «mito o verdad».",
  hashtags="#mitoOverdad #EPP #seguridadlaboral #faena #WolfPatrol",
  portada="MITO O VERDAD", variante="Ángulo B: una sola pregunta por reel (formato 'Mito del día').",
  verificar=["Las 3 respuestas son criterio general de seguridad; confirmar con tu prevencionista si vas a citarlas como norma."])

# ---------------------------------------------------------------- 11
R(num=11, slug="silice-el-polvo-que-no-ves", tema="Sílice: el polvo que no ves", serie="Salud en faena",
  objetivo="Compartidos (sends)", cta="Mándaselo al que corta sin máscara.", urgencia="Cualquier fecha.",
  hooks=[
    H("Curiosidad", "El polvo que más daña es el que no ves.", "EL POLVO QUE NO VES", "Rayo de luz con polvo."),
    H("Resultado concreto", "La silicosis no tiene cura.", "SIN CURA", "Pantalla negra, texto blanco."),
    H("Pregunta al dolor", "¿Cortas hormigón o cerámica sin respirador?", "¿CORTAS SIN RESPIRADOR?", "Amoladora cortando."),
    H("Error común", "Barrer en seco te hace respirar lo que ya había caído.", "NO BARRAS EN SECO", "Escoba levantando polvo."),
    H("Lista / número", "3 trabajos que sueltan sílice sin avisar.", "3 TRABAJOS CON SÍLICE", "Tres iconos."),
  ],
  escenas=[
    S(2.4, "El polvo que más daña es el que no ves ni sientes.", "EL POLVO QUE NO VES", "", "alerta", "punch", "c", ["clip:rayo de luz con polvo / corte de hormigón"], "golpe"),
    S(2.6, "Cortar hormigón, cerámica o piedra suelta polvo de sílice.", "HORMIGÓN · CERÁMICA · PIEDRA", "sueltan sílice", "alerta", "zi", "c", ["foto:corte de hormigón con amoladora"], "whoosh"),
    S(2.4, "La silicosis no tiene cura.", "LA SILICOSIS NO TIENE CURA", "", "cruz", "punch", "r", [], "golpe"),
    S(2.6, "Usa respirador con el filtro correcto y que selle bien en la cara.", "RESPIRADOR + FILTRO CORRECTO", "que selle en la cara", "check", "zi", "v", ["foto:respirador full face / media máscara con filtro (catálogo)"], "ding"),
    S(2.4, "Y no te lo bajes para hablar.", "NO TE LO BAJES PARA HABLAR", "", "cruz", "pl", "c", [], "whoosh"),
    S(2.6, "Mándaselo al que corta sin máscara. La manada se cuida.", "MÁNDASELO AL QUE CORTA SIN MÁSCARA", "Historia ilustrativa", "", "fix", "n", [], "ding"),
  ],
  caption="El polvo de sílice no se ve, no se siente… y la silicosis no tiene cura. 😷 Mándaselo al que corta sin máscara. 🐺",
  hashtags="#silicosis #proteccionrespiratoria #EPP #construccion #WolfPatrol",
  portada="EL POLVO QUE NO VES", variante="Ángulo B: abrir con 'cámara lenta' del polvo en un rayo de luz.",
  verificar=["Dato 'silicosis sin cura' viene de tu reel anterior; confirmar fuente."])

# ---------------------------------------------------------------- 12
R(num=12, slug="primer-dia-ella-zapatos-talla-40", tema="Historia: el primer día de ella con zapatos talla 40", serie="Historias de faena",
  objetivo="Compartidos (sends)", cta="Etiqueta a la compañera que necesita esto.", urgencia="Cualquier fecha.",
  hooks=[
    H("Pregunta al dolor", "¿Te pasaron zapatos talla 40 «porque es lo que hay»?", "TALLA 40 «LO QUE HAY»", "Pies pequeños en zapato grande."),
    H("Visual / acción", "(cámara a los pies) Un paso. Se le sale el zapato.", "UN PASO…", "Zapato que se sale."),
    H("Contradicción", "El EPP no puede ser unisex si no calza.", "EL EPP TIENE QUE CALZAR", "Texto sobre zapato."),
    H("Curiosidad", "Lo que le pasó en su primera semana en faena.", "SU PRIMERA SEMANA", "Reloj de pared."),
    H("Resultado concreto", "Ampollas, tropiezos y 3 días a medias.", "ASÍ TERMINÓ SU SEMANA", "Pie con parche."),
  ],
  escenas=[
    S(2.4, "Primer día: le pasan zapatos talla 40.", "TALLA 40, «LO QUE HAY»", "", "alerta", "punch", "a", ["clip:cámara a los pies caminando con zapato grande (actuado)"], "whoosh"),
    S(2.4, "Se tropieza, le salen ampollas y termina el día agotada.", "TROPIEZOS Y AMPOLLAS", "", "cruz", "zi", "r", ["foto:pie con ampolla / parche (ilustrativo)"], "golpe"),
    S(2.4, "Un zapato grande no solo incomoda: te hace caer.", "UN ZAPATO GRANDE TE HACE CAER", "", "alerta", "pl", "c", [], "whoosh"),
    S(2.6, "Existe EPP para mujer: calzado desde la talla 35 y chalecos que calzan.", "EPP PARA MUJER EXISTE", "calzado desde talla 35", "check", "zi", "v", ["foto:calzado de seguridad Femme (catálogo)", "foto:chaleco mujer (catálogo)"], "ding"),
    S(2.4, "Etiqueta a la compañera que necesita ver esto. La manada se cuida.", "ETIQUETA A LA COMPAÑERA", "Historia ilustrativa · wolfpatrol.cl", "", "fix", "n", [], "ding"),
  ],
  caption="En faena también hay mujeres, y su EPP tiene que calzar. 👢🐺 Etiqueta a la compañera que necesita ver esto.\nHistoria ilustrativa.",
  hashtags="#EPPmujer #mujeresenfaena #mujeresenmineria #seguridadlaboral #WolfPatrol",
  portada="TALLA 40, «LO QUE HAY»", variante="Ángulo B: en primera persona, texto en pantalla como diario.",
  verificar=["Escena actuada: mantener 'Historia ilustrativa'.", "Talla 35 en calzado Femme según tu reel; confirmar catálogo."])

# ---------------------------------------------------------------- 13
R(num=13, slug="regalo-de-navidad-para-tu-cuadrilla", tema="Regalo de Navidad para tu cuadrilla", serie="Fin de año",
  objetivo="Compartidos (sends) + ventas B2B", cta="Etiqueta a quien decide el regalo de tu empresa.", urgencia="PUBLICAR ANTES DEL 23-DIC.",
  hooks=[
    H("Pregunta al dolor", "¿Qué le regalas a tu equipo esta Navidad?", "¿QUÉ REGALARLES?", "Caja de regalo."),
    H("Contradicción", "El mejor regalo de empresa no es una canasta.", "NO ES UNA CANASTA", "Canasta tachada."),
    H("Resultado concreto", "Algo que usan todos los días, con su nombre.", "CON SU NOMBRE", "Parche bordado."),
    H("Curiosidad", "Este regalo lo usan los 365 días.", "LO USAN 365 DÍAS", "Calendario."),
    H("Lista / número", "3 regalos de Navidad que tu cuadrilla sí va a usar.", "3 REGALOS ÚTILES", "Tres productos."),
  ],
  escenas=[
    S(2.2, "¿Qué le regalas a tu equipo esta Navidad?", "¿QUÉ LES REGALAS?", "", "alerta", "punch", "r", ["foto:caja de regalo con ropa de trabajo"], "ding"),
    S(2.4, "Algo que usen todos los días.", "ALGO QUE USEN TODOS LOS DÍAS", "", "check", "zi", "c", ["foto:polera/chaleco de trabajo (catálogo)"], "whoosh"),
    S(2.4, "Con el logo de tu empresa y su nombre.", "CON LOGO Y CON SU NOMBRE", "", "check", "pl", "a", ["foto:parche bordado con nombre (catálogo)", "foto:polera con logo"], "whoosh"),
    S(2.4, "Ropa de trabajo, EPP o un kit de verano.", "ROPA · EPP · KIT DE VERANO", "", "sol", "pr", "c", ["foto:kit verano en faena (catálogo)"], "whoosh"),
    S(2.4, "Factura, precio por volumen y despacho a todo Chile.", "FACTURA · VOLUMEN · DESPACHO", "a todo Chile", "check", "zi", "c", [], "ding"),
    S(2.6, "Etiqueta a quien decide el regalo de tu empresa. Feliz Navidad, manada.", "ETIQUETA A QUIEN DECIDE", "wolfpatrol.cl · link en la bio", "", "fix", "n", [], "ding"),
  ],
  caption="El mejor regalo de Navidad para tu equipo: algo que usen todos los días, con su nombre y el logo de tu empresa. 🎄🐺 Etiqueta a quien decide el regalo en tu empresa.\nCotiza en wolfpatrol.cl · link en la bio.",
  hashtags="#RegaloEmpresa #RopaDeTrabajo #Navidad #Chile #WolfPatrol",
  portada="¿QUÉ LES REGALAS?", variante="Ángulo B: 'desempacando' el regalo (formato unboxing de 10 s).",
  verificar=["Plazos de despacho antes de Navidad: confirmar con logística antes de prometer fechas.", "Música: usar audio de tendencia dentro de la app de Instagram, no bajar canciones con copyright."])

# ---------------------------------------------------------------- 14
R(num=14, slug="5-reglas-que-no-se-negocian-2027", tema="5 reglas de seguridad que no se negocian en 2027", serie="Fin de año",
  objetivo="Seguidores (resumen)", cta="Síguenos para el 2027.", urgencia="Publicar 27-31 dic.",
  hooks=[
    H("Lista / número", "5 reglas de seguridad que no se negocian en 2027.", "5 REGLAS 2027", "Número 5 gigante."),
    H("Contradicción", "El próximo año no se negocia esto.", "NO SE NEGOCIA", "Mano que tacha 'negociar'."),
    H("Resultado concreto", "Lo que repetimos todo el año, en 20 segundos.", "EL AÑO EN 20 SEGUNDOS", "Cronómetro."),
    H("Pregunta al dolor", "¿Cuál de estas 5 incumpliste este año?", "¿CUÁL INCUMPLISTE?", "Lista."),
    H("Curiosidad", "Lo que más repetimos en 2026.", "LO MÁS REPETIDO DE 2026", "Calendario 2026."),
  ],
  escenas=[
    S(2.2, "Cinco reglas de seguridad que no se negocian en 2027.", "5 REGLAS PARA 2027", "no se negocian", "alerta", "punch", "a", [], "golpe"),
    S(2.4, "Uno: revisa el arnés antes de subir.", "1 · REVISA EL ARNÉS", "antes de subir", "check", "zi", "c", [], "ding"),
    S(2.4, "Dos: si dejó de sudar y está rojo, llama al 131.", "2 · SI NO SUDA: 131", "", "alerta", "pl", "r", [], "ding"),
    S(2.4, "Tres: los tapones se ponen bien o no sirven.", "3 · TAPONES BIEN PUESTOS", "", "check", "pr", "c", [], "ding"),
    S(2.4, "Cuatro: el polvo que no ves, igual daña.", "4 · EL POLVO QUE NO VES DAÑA", "", "alerta", "zi", "c", [], "ding"),
    S(2.4, "Cinco: el EPP tiene que calzar, y tiene que ser tuyo.", "5 · TU EPP TIENE QUE CALZAR", "", "check", "zo", "c", [], "ding"),
    S(2.6, "Síguenos para empezar el 2027 con la manada. Feliz año.", "SÍGUENOS PARA EL 2027", "La manada se cuida", "", "fix", "n", [], "ding"),
  ],
  caption="5 reglas que no se negocian en 2027. 🐺 Síguenos para empezar el año con la manada.",
  hashtags="#2027 #seguridadlaboral #prevencionderiesgos #EPP #WolfPatrol",
  portada="5 REGLAS 2027", variante="Ángulo B: formato 'resumen del año' mostrando miniaturas de tus reels más vistos.",
  verificar=[])

# ---------------------------------------------------------------- 15
R(num=15, slug="indice-uv-semaforo", tema="Índice UV por color: qué hacer en cada uno", serie="Verano seguro",
  objetivo="Guardados (saves)", cta="Guárdalo para el verano.", urgencia="Diciembre-febrero.",
  hooks=[
    H("Visual / acción", "(5 colores en secuencia) Qué hacer en cada color del UV.", "EL SEMÁFORO DEL SOL", "Cinco pantallas de color."),
    H("Pregunta al dolor", "¿Sabes qué significa el UV 8?", "¿QUÉ ES UV 8?", "Número 8 en rojo."),
    H("Error común", "Mirar solo la temperatura y no el índice UV.", "MIRA EL UV, NO LA TEMP.", "Termómetro vs UV."),
    H("Lista / número", "5 colores del UV y qué hacer en cada uno.", "5 COLORES · 5 ACCIONES", "Paleta."),
    H("Curiosidad", "Un día nublado también puede quemarte.", "NUBLADO TAMBIÉN QUEMA", "Cielo nublado."),
  ],
  escenas=[
    S(2.2, "El semáforo del sol: qué hacer en cada color del índice UV.", "EL SEMÁFORO DEL SOL", "índice UV", "sol", "punch", "a", [], "whoosh"),
    S(2.4, "Verde, UV 1 a 2, bajo: lentes y listo.", "VERDE · UV 1–2", "bajo: lentes", "sol", "zi", "v", [], "ding"),
    S(2.4, "Amarillo, 3 a 5: bloqueador y gorro.", "AMARILLO · UV 3–5", "moderado: bloqueador y gorro", "sol", "zi", "a", [], "ding"),
    S(2.4, "Naranja, 6 a 7: sombra al mediodía y nuca cubierta.", "NARANJA · UV 6–7", "alto: sombra al mediodía + nuca", "sol", "zi", "n", [], "ding"),
    S(2.4, "Rojo, 8 a 10: menos exposición y pausas a la sombra.", "ROJO · UV 8–10", "muy alto: pausas a la sombra", "alerta", "zi", "r", [], "ding"),
    S(2.4, "Violeta, 11 o más: evita el sol directo.", "VIOLETA · UV 11+", "extremo: máxima protección", "alerta", "zi", "p", [], "ding"),
    S(2.4, "Guárdalo para el verano. La manada se cuida.", "GUÁRDALO PARA EL VERANO", "wolfpatrol.cl · kit de verano", "", "fix", "c", [], "ding"),
  ],
  caption="El semáforo del sol para trabajar al aire libre. ☀️ Guárdalo para todo el verano. 🐺\n[VERIFICAR rangos contra la escala OMS/DMC antes de publicar].",
  hashtags="#IndiceUV #proteccionsolar #trabajoalairelibre #seguridadlaboral #WolfPatrol",
  portada="EL SEMÁFORO DEL SOL", variante="Ángulo B: un reel por color (serie de 5).",
  verificar=["Rangos UV: escala OMS (verde 1-2, amarillo 3-5, naranja 6-7, rojo 8-10, violeta 11+). Confirmar con DMC.", "Las acciones por color son recomendaciones generales."])

# ---------------------------------------------------------------- 16
R(num=16, slug="trabajos-en-caliente-una-chispa", tema="Trabajo en caliente en verano: una chispa basta", serie="Verano seguro",
  objetivo="Guardados (saves)", cta="Guárdalo para tu próximo trabajo en caliente.", urgencia="Temporada de incendios (verano).",
  hooks=[
    H("Curiosidad", "Una chispa de esmeril puede partir un incendio.", "UNA CHISPA BASTA", "Chispas en cámara lenta."),
    H("Lista / número", "4 cosas antes de soldar o esmerilar en verano.", "4 COSAS ANTES DE SOLDAR", "Cuatro casillas."),
    H("Error común", "El error de soldar con material inflamable cerca.", "NADA INFLAMABLE CERCA", "Cartón junto a chispas."),
    H("Pregunta al dolor", "¿Tienes el extintor a la mano cuando sueldas?", "¿EXTINTOR A LA MANO?", "Extintor al fondo."),
    H("Contradicción", "Apagaste el equipo: el riesgo sigue.", "APAGAR NO ES TERMINAR", "Interruptor apagado."),
  ],
  escenas=[
    S(2.2, "Una chispa de esmeril o soldadura puede partir un incendio.", "UNA CHISPA BASTA", "", "alerta", "punch", "r", ["clip:chispas de esmeril en cámara lenta"], "golpe"),
    S(2.4, "Uno: retira todo lo inflamable del área.", "1 · RETIRA LO INFLAMABLE", "", "check", "zi", "c", ["foto:zona despejada de cartón y madera"], "ding"),
    S(2.4, "Dos: extintor cargado y a la mano.", "2 · EXTINTOR A LA MANO", "", "check", "pl", "c", ["foto:extintor junto al puesto (catálogo)"], "ding"),
    S(2.4, "Tres: una persona vigilando dónde caen las chispas.", "3 · ALGUIEN VIGILA", "dónde caen las chispas", "check", "pr", "c", [], "ding"),
    S(2.6, "Cuatro: revisa el lugar un rato después de terminar.", "4 · REVISA DESPUÉS", "un rato tras terminar", "reloj", "zi", "c", [], "ding"),
    S(2.4, "Guárdalo para tu próximo trabajo en caliente. La manada se cuida.", "GUÁRDALO", "para tu próximo trabajo en caliente", "", "fix", "n", [], "ding"),
  ],
  caption="Una chispa basta. 🔥 Guarda los 4 pasos para tu próximo trabajo en caliente. 🐺",
  hashtags="#TrabajosEnCaliente #soldadura #PrevencionDeIncendios #seguridadlaboral #WolfPatrol",
  portada="UNA CHISPA BASTA", variante="Ángulo B: contraste 'antes/después' de un área despejada vs. con cartones.",
  verificar=["Los pasos son criterio general; los permisos de trabajo en caliente dependen de cada empresa/obra."])

# ---------------------------------------------------------------- 17
R(num=17, slug="primeros-20-segundos-quemadura-y-corte", tema="Primeros 20 segundos: quemadura y corte", serie="Primeros 20 segundos",
  objetivo="Seguidores (serie)", cta="Síguenos para el próximo episodio.", urgencia="Cualquier fecha.",
  hooks=[
    H("Pregunta al dolor", "¿Te quemaste o te cortaste? Lo que haces en 20 segundos importa.", "LOS PRIMEROS 20 SEGUNDOS", "Cronómetro."),
    H("Error común", "El error con una quemadura: ponerle hielo.", "NO LE PONGAS HIELO", "Hielo tachado."),
    H("Lista / número", "2 accidentes, 2 reglas simples.", "2 ACCIDENTES · 2 REGLAS", "Dos iconos."),
    H("Contradicción", "No revientes la ampolla.", "NO LA REVIENTES", "Mano que se aleja."),
    H("Visual / acción", "(corte) Mano con herida, presión directa.", "PRESIÓN DIRECTA", "Mano presionando paño."),
  ],
  escenas=[
    S(2.2, "Primeros veinte segundos: quemadura y corte.", "PRIMEROS 20 SEGUNDOS", "quemadura y corte", "reloj", "punch", "r", [], "golpe"),
    S(2.4, "Quemadura: enfría con agua fresca corriente varios minutos.", "QUEMADURA: AGUA FRESCA", "varios minutos · agua corriente", "gota", "zi", "c", ["clip:agua corriendo sobre la mano (ilustrativo)"], "whoosh"),
    S(2.4, "Sin hielo, y no revientes las ampollas.", "SIN HIELO · NO REVIENTES", "", "cruz", "pl", "r", [], "whoosh"),
    S(2.4, "Corte: presión directa con un paño limpio.", "CORTE: PRESIÓN DIRECTA", "paño limpio", "check", "pr", "c", ["clip:presión con paño sobre herida (ilustrativo)"], "whoosh"),
    S(2.6, "Si sangra mucho, es grande o es profunda: urgencia, 131.", "SI ES GRANDE O PROFUNDA: 131", "", "alerta", "punch", "r", [], "golpe"),
    S(2.4, "Esto no reemplaza la atención médica.", "NO REEMPLAZA LA ATENCIÓN MÉDICA", "SAMU 131", "alerta", "fix", "c", [], ""),
    S(2.4, "Síguenos para el próximo episodio. La manada se cuida.", "SÍGUENOS: PRÓXIMO EPISODIO", "", "", "fix", "n", [], "ding"),
  ],
  caption="Primeros 20 segundos, episodio 2: quemadura y corte. 🐺 Síguenos para el próximo episodio.\nNo reemplaza la atención médica. SAMU 131.",
  hashtags="#PrimerosAuxilios #seguridadlaboral #prevencionderiesgos #faena #WolfPatrol",
  portada="PRIMEROS 20 SEGUNDOS", variante="Ángulo B: solo quemadura, con cronómetro de 20 s.",
  verificar=["Ep. 1 fue tu reel del ojo. Revisa el contenido con un prevencionista o paramédico antes de publicar.", "Tiempo de enfriado ('varios minutos') sin cifra a propósito."])

# ---------------------------------------------------------------- 18
R(num=18, slug="cuanto-cuesta-no-usar-epp", tema="¿Cuánto cuesta no usar EPP?", serie="Cuentas claras",
  objetivo="Compartidos (sends)", cta="Mándaselo a quien compra los EPP.", urgencia="Cualquier fecha.",
  hooks=[
    H("Contradicción", "El EPP no es un gasto. Mira lo que cuesta no usarlo.", "¿GASTO O INVERSIÓN?", "Balanza."),
    H("Pregunta al dolor", "¿Cuánto cuesta un clavo en el pie?", "¿CUÁNTO CUESTA UN CLAVO?", "Clavo en suela."),
    H("Resultado concreto", "Un par de zapatos vs. semanas de licencia.", "ZAPATOS VS. LICENCIA", "Dos platos de balanza."),
    H("Curiosidad", "La cuenta que nadie hace antes de un accidente.", "LA CUENTA QUE NADIE HACE", "Calculadora."),
    H("Error común", "Ahorrar en EPP es lo más caro que hay.", "AHORRAR EN EPP SALE CARO", "Billete tachado."),
  ],
  escenas=[
    S(2.4, "¿Cuánto cuesta un clavo en el pie?", "¿CUÁNTO CUESTA UN CLAVO?", "", "alerta", "punch", "r", ["foto:clavo atravesando suela (ilustrativo)"], "golpe"),
    S(2.6, "Dolor, licencia, días sin pega.", "DOLOR · LICENCIA · DÍAS SIN PEGA", "", "cruz", "zi", "c", [], "whoosh"),
    S(2.4, "Del otro lado: un par de zapatos con planta anticlavo.", "EL OTRO LADO: UN PAR DE ZAPATOS", "planta anticlavo", "check", "pl", "v", ["foto:zapato de seguridad con plantilla antiperforante (catálogo)"], "ding"),
    S(2.4, "El EPP no es un gasto: es lo que te deja volver a casa.", "NO ES UN GASTO", "es volver a casa", "check", "punch", "a", [], "golpe"),
    S(2.6, "Mándaselo a quien compra los EPP en tu empresa. La manada se cuida.", "MÁNDASELO A QUIEN COMPRA", "wolfpatrol.cl · precio por volumen", "", "fix", "n", [], "ding"),
  ],
  caption="El EPP no es un gasto: es lo que te deja volver a casa. 🐺 Mándaselo a quien compra los EPP en tu empresa.",
  hashtags="#EPP #calzadodeseguridad #prevencionderiesgos #seguridadlaboral #WolfPatrol",
  portada="¿CUÁNTO CUESTA UN CLAVO?", variante="Ángulo B: versión con cifras reales (precio del zapato vs. costo de una licencia) [VERIFICAR].",
  verificar=["No se muestran cifras a propósito. Si agregas precios o costos de licencias, usa datos reales y vigentes."])

# ---------------------------------------------------------------- 19
R(num=19, slug="a-o-b-que-zapato-elegir", tema="A o B: ¿qué zapato de seguridad te toca?", serie="A o B",
  objetivo="Comentarios (comments)", cta="Comenta A o B.", urgencia="Cualquier fecha.",
  hooks=[
    H("Pregunta al dolor", "¿Frío y lluvia, o taller y aceite? Elige A o B.", "¿A O B?", "Pantalla dividida."),
    H("Contradicción", "Dos zapatos iguales por fuera. Distintos por dentro.", "IGUALES POR FUERA", "Dos zapatos idénticos."),
    H("Error común", "El error de comprar el zapato por la foto.", "NO COMPRES POR LA FOTO", "Foto tachada."),
    H("Lista / número", "2 zapatos, 2 trabajos distintos.", "2 ZAPATOS · 2 TRABAJOS", "Dos tarjetas."),
    H("Curiosidad", "Te decimos cuál es tu zapato si comentas.", "COMENTA Y TE DECIMOS", "Globo de comentario."),
  ],
  escenas=[
    S(2.4, "Dos zapatos que se ven iguales por fuera. La diferencia está adentro.", "IGUALES POR FUERA", "distintos por dentro", "alerta", "punch", "a", ["foto:dos zapatos de seguridad idénticos por fuera"], "whoosh"),
    S(2.6, "A: para frío y lluvia. Impermeable y abrigado.", "A · FRÍO Y LLUVIA", "impermeable + forro", "gota", "pl", "c", ["foto:zapato A impermeable/forrado (catálogo)"], "whoosh"),
    S(2.6, "B: para taller y aceite. Suela que resiste hidrocarburos.", "B · TALLER Y ACEITE", "suela antideslizante, resiste hidrocarburos", "alerta", "pr", "n", ["foto:zapato B suela hidrocarburos (catálogo)"], "whoosh"),
    S(2.4, "¿Cuál eres tú? Comenta A o B.", "¿A O B?", "", "alerta", "punch", "a", [], "ding"),
    S(2.6, "Comenta tu letra y te decimos cuál te conviene. La manada se cuida.", "COMENTA A O B", "te decimos cuál te conviene · wolfpatrol.cl", "", "fix", "n", [], "ding"),
  ],
  caption="¿Frío y lluvia (A) o taller y aceite (B)? 🥾 Comenta tu letra y te decimos cuál te conviene. 🐺",
  hashtags="#zapatosdeseguridad #EPP #calzadodeseguridad #faena #WolfPatrol",
  portada="¿A O B?", variante="Ángulo B: tres opciones (A, B, C) para sumar más respuestas.",
  verificar=["Elegir 2 modelos reales del catálogo y confirmar sus características antes de afirmar 'impermeable', 'forro', etc."])

# ---------------------------------------------------------------- 20
R(num=20, slug="detras-de-camara-kit-de-una-cuadrilla", tema="Detrás de cámara: así armamos el kit de una cuadrilla", serie="Detrás de cámara",
  objetivo="Seguidores (marca)", cta="Síguenos para ver el próximo pedido.", urgencia="Cualquier fecha.",
  hooks=[
    H("Visual / acción", "(empaque rápido) Llega un pedido para toda una cuadrilla…", "LLEGA UN PEDIDO", "Caja abriéndose en timelapse."),
    H("Curiosidad", "Así sale un pedido para toda una cuadrilla.", "ASÍ SALE UN PEDIDO", "Bodega."),
    H("Resultado concreto", "De la orden al despacho en un reel.", "DE LA ORDEN AL DESPACHO", "Timeline."),
    H("Pregunta al dolor", "¿Cómo se arma el EPP de una cuadrilla entera?", "¿CÓMO SE ARMA UN KIT?", "Mesa de armado."),
    H("Lista / número", "4 pasos para equipar a tu cuadrilla.", "4 PASOS", "Cuatro cajas."),
  ],
  escenas=[
    S(2.2, "Llega un pedido para toda una cuadrilla. Así lo armamos.", "LLEGA UN PEDIDO", "para toda una cuadrilla", "alerta", "punch", "a", ["clip:caja/pedido llegando (timelapse en bodega)"], "whoosh"),
    S(2.4, "Uno: elegimos el EPP según el riesgo de cada trabajo.", "1 · EPP SEGÚN EL RIESGO", "", "check", "zi", "c", ["clip:seleccionando productos en bodega"], "ding"),
    S(2.4, "Dos: revisamos talla y cantidad, persona por persona.", "2 · TALLA Y CANTIDAD", "", "check", "pl", "c", ["clip:revisando tallas con lista"], "ding"),
    S(2.4, "Tres: lo empacamos con cuidado.", "3 · EMPAQUE", "", "check", "pr", "c", ["clip:empacando caja (timelapse)"], "ding"),
    S(2.4, "Cuatro: despacho a todo Chile, con factura.", "4 · DESPACHO A TODO CHILE", "con factura", "check", "zi", "v", ["clip:caja saliendo / etiqueta de despacho"], "ding"),
    S(2.6, "Síguenos para ver el próximo pedido. La manada se cuida.", "SÍGUENOS: PRÓXIMO PEDIDO", "wolfpatrol.cl", "", "fix", "n", [], "ding"),
  ],
  caption="Así armamos el kit de una cuadrilla, de la orden al despacho. 📦🐺 Síguenos para ver el próximo pedido.",
  hashtags="#detrasdecamara #EPP #ropadetrabajo #Chile #WolfPatrol",
  portada="LLEGA UN PEDIDO", variante="Ángulo B: formato ASMR (solo sonidos de empaque, sin voz).",
  verificar=["Necesitas grabar tu bodega real. No inventes el tamaño del pedido: usa uno real."])

assert len(REELS) == 20, len(REELS)
