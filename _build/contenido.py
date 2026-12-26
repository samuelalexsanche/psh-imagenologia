# Contenido del sitio. Edita aquí y corre: python _build/build.py
NEGOCIO = dict(
    nombre="PS&H Imagenología Laboratorio", lema="Especialistas en el diagnóstico",
    tel="33 1814 1094", tel_e164="+523318141094",
    wa="33 1822 7560", wa_num="523318227560",
    correo="facturaspsh@outlook.com",
    calle="Diagonal Golfo de Cortés 4114, Local 3", colonia="Monraz", cp="44670", ciudad="Guadalajara", estado="Jalisco",
    horario=[("Lunes a viernes", "7:30 a 20:00", "1-5", "07:30", "20:00"), ("Sábado", "8:00 a 14:00", "6", "08:00", "14:00"), ("Domingo", "Cerrado", "0", "", "")],
)
URL = "https://samuelalexsanche.github.io/psh-imagenologia/"
# Vista previa: PUBLICO = False (noindex y robots cerrado). Al aprobar el cliente: cambia URL a su dominio y PUBLICO a True.
PUBLICO = False
FECHA = "2026-12-26"; FECHA_T = "26 de diciembre de 2026"  # última revisión del contenido

# slug, nombre, nombre corto, frase, etc.
E = [
dict(slug="rayos-x", n="Rayos X", foto="rayos-x", alt="Manos sosteniendo una radiografía de tórax a contraluz",
  t="Rayos X y radiografías en Guadalajara, Monraz", d="Radiografías en Monraz, Guadalajara. Para qué sirven, cómo es el estudio y qué hacer antes de venir. Agenda por WhatsApp con PS&H.",
  lead="La forma más rápida de ver un hueso, una articulación o el tórax.",
  que="Una radiografía usa una dosis pequeña de rayos X para formar una imagen. El hueso los detiene y sale blanco; el aire los deja pasar y sale negro. Por eso suele ser el primer estudio después de un golpe o ante una tos que no se quita.",
  usos=["Golpes, fracturas y dolor en articulaciones","Tórax: pulmones y silueta del corazón","Columna y postura","Seguimiento de una fractura que está sanando"],
  pasos=[("Te preparas","Te quitas lo metálico de la zona: cadenas, aretes, cinturón o brasier con varilla."),("Te acomodan","El personal te coloca de pie, sentado o acostado, según la parte del cuerpo."),("Te quedas quieto","Cada toma dura un instante. A veces te piden contener la respiración.")],
  prep=["Trae tu orden médica","Usa ropa cómoda, sin cierres ni botones metálicos en la zona","Trae radiografías anteriores si las tienes"], avisa=["Estás embarazada o crees que podrías estarlo"],
  faq=[("¿Duele una radiografía?","No. Puede incomodar la posición si la zona está lastimada, pero la toma en sí no se siente."),("¿Necesito ayuno para unos rayos X?","Para la mayoría de las radiografías simples, no. Algunos estudios especiales sí llevan preparación, y te la confirmamos al agendar."),("¿Cuánta radiación recibo?","Es una dosis baja y se usa solo la necesaria. Si te preocupa porque te has hecho varios estudios, coméntalo con tu médico.")]),
dict(slug="tomografia", n="Tomografía axial multicorte", c="Tomografía", foto="tomografia", alt="Persona recostada en un tomógrafo con las líneas láser de posicionamiento",
  t="Tomografía multicorte (TAC) en Guadalajara", d="Tomografía axial multicorte en Guadalajara: qué muestra, cuándo lleva contraste, cómo prepararte y cómo agendar por WhatsApp con PS&H.",
  lead="Tu cuerpo en rebanadas muy delgadas, para verlo por dentro desde cualquier ángulo.",
  que="La tomografía es un estudio de rayos X que ve el cuerpo en cortes delgados. El tomógrafo gira alrededor de ti y toma muchos cortes en segundos. La computadora los une y tu médico puede revisar hueso, órganos y vasos sin que se encimen unos con otros, como pasa en una radiografía.",
  usos=["Golpes en la cabeza y dolor de cabeza intenso","Tórax y pulmones","Dolor abdominal y piedras en el riñón","Fracturas complejas y planeación de cirugías"],
  pasos=[("Te recuestas","La camilla entra en un aro ancho y corto. Tu cabeza queda fuera en muchos estudios."),("Contraste, si tu médico lo pidió","Se aplica por una vena. Es normal sentir calor unos segundos."),("La camilla avanza","El equipo toma los cortes mientras contienes la respiración un momento.")],
  prep=["Trae tu orden médica completa: dice si lleva contraste","Pregunta si tu estudio requiere ayuno","Trae tus estudios anteriores","Si lleva contraste, pregunta si necesitas un análisis de creatinina reciente"], avisa=["Has tenido alergia a un medio de contraste","Tienes enfermedad del riñón","Tomas metformina","Estás embarazada o crees que podrías estarlo"],
  faq=[("¿Qué significa multicorte?","Que el equipo toma varios cortes en cada vuelta. Así el estudio es más corto y las imágenes salen con más detalle."),("¿Siempre lleva contraste?","No. Depende de lo que tu médico quiera ver. La orden lo indica como «simple» o «contrastada»."),("¿En qué se diferencia de la resonancia?","La tomografía usa rayos X, es muy rápida y muestra muy bien hueso, pulmón y sangrados. La resonancia usa un imán, tarda más y distingue mejor los tejidos blandos.")]),
dict(slug="angiotomografia", n="Angiotomografía", foto="angiotomografia", alt="Ilustración del corazón, las arterias y las venas dentro del tórax",
  t="Angiotomografía de arterias y venas en Guadalajara", d="Angiotomografía en Guadalajara para ver arterias y venas en 3D. Conoce para qué sirve, la preparación con contraste y agenda con PS&H.",
  lead="Una tomografía hecha para seguir el camino de la sangre.",
  que="La angiotomografía es una tomografía con contraste, tomada en el momento exacto en que ese contraste llena tus arterias o tus venas. El resultado es un mapa en tres dimensiones de los vasos, sin necesidad de un cateterismo.",
  usos=["Aneurismas y dilatación de la aorta","Arterias tapadas o estrechas","Sospecha de coágulos en los pulmones","Revisión de vasos antes de una cirugía"],
  pasos=[("Te colocan una vía","Una aguja delgada en el brazo, por donde entra el contraste."),("Se sincroniza la toma","El equipo espera a que el contraste llegue a la zona. Vas a sentir calor unos segundos."),("Se arma el mapa","Con los cortes se reconstruyen los vasos en 3D para que los revise el especialista.")],
  prep=["Trae tu orden médica","Pregunta cuántas horas de ayuno necesitas","Pregunta si necesitas un análisis de creatinina reciente","Toma agua después del estudio, salvo que tu médico te la limite"], avisa=["Has tenido alergia a un medio de contraste","Tienes enfermedad del riñón","Tomas metformina","Estás embarazada o lactando"],
  faq=[("¿Es lo mismo que un cateterismo?","No. En la angiotomografía solo se pone una vía en el brazo. En un cateterismo se introduce un tubo delgado hasta el vaso."),("¿Qué se siente con el contraste?","Calor en el cuerpo y a veces sabor metálico, durante unos segundos. Si sientes comezón o te falta el aire, avisa de inmediato al personal."),("¿Puedo manejar después?","Por lo general sí. Si te dieron algún medicamento para relajarte, ven acompañado.")]),
dict(slug="resonancia-magnetica", n="Resonancia magnética de campo abierto", c="Resonancia magnética", foto="resonancia", alt="Equipo de resonancia magnética de campo abierto con la camilla al frente",
  t="Resonancia magnética abierta en Guadalajara", d="Resonancia magnética de campo abierto en Guadalajara, sin túnel cerrado. Ideal si te da claustrofobia. Preparación y citas con PS&H.",
  lead="Sin túnel cerrado. Los lados quedan libres mientras dura el estudio.",
  que="La resonancia magnética usa un imán y ondas de radio, no rayos X, para distinguir tejidos blandos: cerebro, músculos, ligamentos y discos de la columna. El equipo de campo abierto no te encierra en un tubo, así que se tolera mejor si te cuestan los espacios cerrados.",
  usos=["Rodilla, hombro y otras articulaciones","Columna y hernias de disco","Cerebro y sistema nervioso","Músculos, tendones y ligamentos"],
  pasos=[("Dejas afuera todo el metal","Reloj, celular, tarjetas, aretes, pasadores. El imán siempre está encendido."),("Te recuestas entre los dos discos","Uno queda arriba y otro abajo. A los lados hay espacio."),("Escuchas golpeteos","Son parte del estudio. Lo importante es no moverte para que la imagen salga nítida.")],
  prep=["Trae tu orden médica","Ven sin maquillaje en los ojos si es de cabeza","Usa ropa sin metal","Calcula tiempo: tarda más que una tomografía","Trae estudios anteriores de la misma zona"], avisa=["Tienes marcapasos, clips, implantes o esquirlas de metal","Tienes un implante en el oído","Estás embarazada","Los espacios cerrados te dan ansiedad"],
  faq=[("¿Qué es campo abierto?","Es un equipo sin túnel. Los imanes quedan arriba y abajo de ti y los costados están libres. Suele ser más cómodo para personas con claustrofobia, niños y personas de talla grande."),("¿La resonancia usa radiación?","No usa rayos X. Trabaja con un campo magnético y ondas de radio."),("¿Puedo hacerla si tengo una prótesis?","Muchas prótesis son compatibles, pero hay que revisarlo antes. Avísanos al agendar y trae los datos de tu implante.")]),
dict(slug="mastografia", n="Mastografía", foto="mastografia", alt="Imágenes de mastografía en dos monitores de diagnóstico",
  t="Mastografía en Guadalajara: edad y preparación", d="Mastografía en Guadalajara: a qué edad hacerla, cómo prepararte y qué esperar el día del estudio. Agenda por WhatsApp con PS&H.",
  lead="Encuentra cambios en la mama antes de que se puedan sentir.",
  que="La mastografía es una radiografía de la mama. Puede mostrar bolitas y puntos de calcio muy pequeños, cuando todavía no hay molestias. Por eso se hace aunque te sientas bien.",
  usos=["Revisión periódica a partir de los 40 años","Una bolita o un cambio en la piel o el pezón","Seguimiento de un hallazgo anterior","Antecedentes de cáncer de mama en tu familia"],
  pasos=[("Pasas a un espacio privado","Te descubres de la cintura para arriba y te dan una bata."),("Se comprime la mama","Aprieta unos segundos. Así la imagen sale clara y con menos radiación."),("Se repite de cada lado","Normalmente son dos tomas por mama.")],
  prep=["No uses desodorante, talco ni crema ese día: pueden verse en la imagen","Agenda la semana después de tu periodo, cuando hay menos sensibilidad","Ven con blusa y pantalón o falda, no con vestido","Trae tus mastografías anteriores para comparar"], avisa=["Estás embarazada o lactando","Tienes implantes mamarios","Te han operado o tomado una biopsia"],
  faq=[("¿A qué edad debo hacerme la mastografía?","En México, la norma NOM-041-SSA2-2011 recomienda la mastografía de detección de los 40 a los 69 años, cada dos años. Si hay antecedentes en tu familia, tu médico puede pedirla antes."),("¿Duele?","Puede incomodar o doler unos segundos por la compresión. Ayuda hacerla cuando no tienes la mama sensible."),("¿La mastografía sustituye al ultrasonido?","No, se complementan. En mamas densas o en mujeres jóvenes, el médico puede pedir los dos.")]),
dict(slug="ultrasonido", n="Ultrasonido de alta definición", c="Ultrasonido", foto="ultrasonido", alt="Médica realizando un ultrasonido a una paciente embarazada",
  t="Ultrasonido de embarazo y abdomen en Guadalajara", d="Ultrasonido de alta definición en Guadalajara: abdominal, pélvico, de embarazo y más. Preparación para cada tipo y citas con PS&H.",
  lead="Imágenes en movimiento, hechas con sonido.",
  que="El ultrasonido es un estudio que forma imágenes con sonido. El transductor manda ondas que no puedes oír y escucha cómo rebotan. Con ese eco se dibuja la imagen en tiempo real. No usa radiación, por eso es el estudio de siempre en el embarazo.",
  usos=["Embarazo","Hígado, vesícula, riñones","Pélvico: útero, ovarios, próstata, vejiga","Tiroides, mama, músculos y tendones"],
  pasos=[("Te aplican gel","Ayuda a que el sonido pase sin aire de por medio. Se siente frío y se limpia fácil."),("Deslizan el transductor","Presionan un poco sobre la piel y te pueden pedir que cambies de lado."),("Se guardan las imágenes","El especialista las toma mientras explora.")],
  prep=["Abdominal: pregunta cuántas horas de ayuno necesitas","Pélvico: normalmente se pide llegar con la vejiga llena","Tiroides, mama y músculo: por lo general sin preparación","Usa ropa de dos piezas"], avisa=["Tienes una herida o quemadura en la zona","No puedes hacer ayuno por diabetes u otra condición"],
  faq=[("¿Por qué me piden ayuno?","Con el estómago vacío hay menos gas y la vesícula está llena, así que el hígado y la vesícula se ven mejor."),("¿Y por qué con la vejiga llena?","La orina funciona como una ventana: aparta el intestino y deja ver el útero, los ovarios o la próstata."),("¿Es seguro en el embarazo?","Sí. No usa rayos X y se emplea desde hace décadas en el control prenatal, cuando lo pide tu médico.")]),
dict(slug="densitometria", n="Densitometría", foto="densitometria", alt="Reportes de densitometría de cadera y columna junto a un modelo de vértebras",
  t="Densitometría ósea en Guadalajara, Monraz", d="Densitometría ósea en Guadalajara para detectar osteoporosis. Quién la necesita, cómo prepararte y cómo agendar con PS&H.",
  lead="Mide qué tan fuerte está tu hueso, antes de que se rompa.",
  que="La densitometría ósea es un estudio con muy poca radiación que mide cuánto mineral hay en tus huesos, casi siempre en la cadera y la columna baja. Sirve para detectar osteoporosis, que no duele ni avisa hasta la primera fractura.",
  usos=["Mujeres después de la menopausia","Personas de 65 años o más","Fracturas con golpes leves","Uso prolongado de cortisona"],
  pasos=[("Te recuestas boca arriba","En una camilla abierta, con ropa ligera."),("El brazo pasa por encima","No te toca ni hace ruido fuerte. Solo tienes que quedarte quieto."),("Se calcula tu resultado","Se compara tu hueso con valores de referencia y se expresa como índice T.")],
  prep=["No tomes suplementos de calcio 24 horas antes","Usa ropa sin cierres ni botones de metal","Trae tu densitometría anterior para comparar"], avisa=["Te hicieron un estudio con contraste en días recientes","Tienes prótesis de cadera o placas en la columna","Estás embarazada o crees que podrías estarlo"],
  faq=[("¿Qué es el índice T?","Compara tu hueso con el de un adulto joven sano. De -1 hacia arriba se considera normal, entre -1 y -2.5 es osteopenia, y -2.5 o menos indica osteoporosis. Tu médico lo interpreta junto con tu historia."),("¿Cada cuánto se repite?","Lo decide tu médico según tu resultado y tu tratamiento."),("¿Es lo mismo que una radiografía?","No. La radiografía muestra la forma del hueso. La densitometría mide su mineral y detecta la pérdida mucho antes.")]),
dict(slug="laboratorio", n="Laboratorio clínico", foto="laboratorio", alt="Tubos de muestra con tapa roja junto a un analizador de laboratorio",
  t="Laboratorio clínico y análisis en Guadalajara", d="Laboratorio clínico en Monraz, Guadalajara. Cómo prepararte para tus análisis de sangre y orina y cómo cotizar tu orden con PS&H.",
  lead="Una muestra pequeña que dice mucho de cómo estás.",
  que="Los análisis de sangre y orina miden cómo trabajan tus riñones, tu hígado, tus defensas y tu metabolismo. Muchas veces acompañan a un estudio de imagen: uno muestra la forma y el otro el funcionamiento.",
  usos=["Revisión general y chequeo","Azúcar, colesterol y triglicéridos","Análisis antes de una cirugía","Creatinina antes de un estudio con contraste"],
  pasos=[("Confirmamos tus datos","Revisa que tu nombre y tu fecha de nacimiento estén bien escritos."),("Se toma la muestra","Un piquete en el brazo. Si te mareas con facilidad, dilo antes."),("Se procesa","Cada tubo va a un análisis distinto según el color de su tapa.")],
  prep=["Trae tu orden médica","Pregunta cuántas horas de ayuno pide tu análisis","Puedes tomar agua natural, salvo que te indiquen lo contrario","No suspendas tus medicinas sin preguntarle a tu médico","Orina: usa un frasco estéril y la primera de la mañana"], avisa=["Tomas anticoagulantes","Te has desmayado al sacarte sangre","Eres alérgico al látex o al adhesivo"],
  faq=[("¿Todos los análisis necesitan ayuno?","No. La biometría hemática, por ejemplo, normalmente no. Glucosa y triglicéridos suelen pedirlo. Mándanos tu orden y te decimos."),("¿Puedo tomar café?","En ayuno solo agua natural. El café, el té y el chicle pueden cambiar algunos resultados."),("¿Qué análisis hacen?","Envíanos una foto de tu orden por WhatsApp y te confirmamos si lo hacemos, cuánto cuesta y cómo prepararte.")]),
]
FAQ = [
("¿Necesito orden médica?","Tráela siempre que la tengas: dice qué zona estudiar y si lleva contraste. Si no la tienes, escríbenos y te decimos en qué estudios es indispensable."),
("¿Cómo sé cuánto cuesta mi estudio?","Envía una foto de tu orden por WhatsApp. El precio depende de la zona, de si lleva contraste y de cuántas partes se estudian."),
("¿Dónde están?","En Diagonal Golfo de Cortés 4114, Local 3, colonia Monraz, en Guadalajara, Jalisco."),
("¿Qué diferencia hay entre tomografía, resonancia y ultrasonido?","La tomografía usa rayos X y es rápida. La resonancia usa un imán y distingue mejor los tejidos blandos. El ultrasonido usa sonido y muestra movimiento en tiempo real. Tu médico elige según lo que necesita ver."),
("Me da claustrofobia. ¿Puedo hacerme una resonancia?","La resonancia que ofrecemos es de campo abierto: no hay túnel y los lados quedan libres. Avísanos al agendar para darte tiempo."),
("Estoy embarazada. ¿Qué estudios puedo hacerme?","El ultrasonido es el de uso habitual. Los que llevan rayos X se evitan salvo que tu médico los considere necesarios. Avísanos siempre antes de cualquier estudio."),
("¿Puedo facturar?","Escribe a facturaspsh@outlook.com con tus datos fiscales y tu comprobante de pago."),
("¿El personal me puede decir qué salió en mi estudio?","El resultado lo interpreta un especialista y te lo explica tu médico, que conoce tu historia. Así evitas una conclusión a medias."),
]
TUBOS = [("Roja","#E0183C","Química sanguínea","Glucosa, colesterol, función del riñón y del hígado. La sangre se deja coagular y se analiza el suero."),("Lila","#8E5BD0","Biometría hemática","Cuenta glóbulos rojos, blancos y plaquetas. Aquí la sangre no debe coagularse."),("Celeste","#4FC3EE","Coagulación","Mide cuánto tarda en formarse un coágulo. Se pide mucho antes de una cirugía."),("Verde","#1FA971","Pruebas en plasma","Se usa cuando conviene un resultado rápido, sin esperar a que la sangre coagule."),("Gris","#8C98A4","Glucosa","Lleva un conservador que evita que las células se coman el azúcar de la muestra.")]

# Títulos en forma de pregunta (así busca la gente y así citan las IA): qué es, cuándo, cómo es, preparación, dónde y cuánto
PREG = {
"rayos-x": ("¿Qué son los rayos X?", "¿Cuándo se pide una radiografía?", "¿Cómo se toma una radiografía?", "¿Cómo me preparo para una radiografía?", "¿Dónde sacar una radiografía en Guadalajara y cuánto cuesta?", "tomamos radiografías"),
"tomografia": ("¿Qué es una tomografía?", "¿Cuándo se pide una tomografía?", "¿Cómo se hace una tomografía?", "¿Cómo me preparo para una tomografía?", "¿Dónde hacerme una tomografía en Guadalajara y cuánto cuesta?", "hacemos tomografía axial multicorte"),
"angiotomografia": ("¿Qué es una angiotomografía?", "¿Cuándo se pide una angiotomografía?", "¿Cómo se hace una angiotomografía?", "¿Cómo me preparo para una angiotomografía?", "¿Dónde hacerme una angiotomografía en Guadalajara y cuánto cuesta?", "hacemos angiotomografía"),
"resonancia-magnetica": ("¿Qué es una resonancia de campo abierto?", "¿Cuándo se pide una resonancia?", "¿Cómo se hace una resonancia?", "¿Cómo me preparo para una resonancia?", "¿Dónde hay resonancia abierta en Guadalajara y cuánto cuesta?", "hacemos resonancia magnética de campo abierto"),
"mastografia": ("¿Qué es una mastografía?", "¿Cuándo se pide una mastografía?", "¿Cómo se hace una mastografía?", "¿Cómo me preparo para una mastografía?", "¿Dónde hacerme una mastografía en Guadalajara y cuánto cuesta?", "hacemos mastografías"),
"ultrasonido": ("¿Qué es un ultrasonido?", "¿Cuándo se pide un ultrasonido?", "¿Cómo se hace un ultrasonido?", "¿Cómo me preparo para un ultrasonido?", "¿Dónde hacerme un ultrasonido en Guadalajara y cuánto cuesta?", "hacemos ultrasonido de alta definición"),
"densitometria": ("¿Qué es una densitometría ósea?", "¿Cuándo se pide una densitometría?", "¿Cómo se hace una densitometría?", "¿Cómo me preparo para una densitometría?", "¿Dónde hacerme una densitometría en Guadalajara y cuánto cuesta?", "hacemos densitometría ósea"),
"laboratorio": ("¿Qué revisa el laboratorio clínico?", "¿Cuándo se piden análisis?", "¿Cómo se toma la muestra?", "¿Cómo me preparo para mis análisis?", "¿Dónde hacerme análisis de sangre en Guadalajara y cuánto cuestan?", "hacemos análisis de sangre y orina"),
}
# Lecturas de instituciones médicas, comprobadas en línea el 26-12-2026
RI = "https://www.radiologyinfo.org/es/info/"; ML = "https://medlineplus.gov/spanish/"
LEER = {
"rayos-x": [("RadiologyInfo: rayos X óseos", RI+"bonerad"), ("MedlinePlus: rayos X", ML+"xrays.html")],
"tomografia": [("RadiologyInfo: TC del cuerpo", RI+"bodyct"), ("MedlinePlus: tomografía computarizada", ML+"ctscans.html")],
"angiotomografia": [("RadiologyInfo: angiografía por TC", RI+"angioct"), ("RadiologyInfo: seguridad de los materiales de contraste", RI+"safety-contrast")],
"resonancia-magnetica": [("RadiologyInfo: resonancia del cuerpo", RI+"bodymr"), ("MedlinePlus: resonancia magnética", ML+"mriscans.html")],
"mastografia": [("RadiologyInfo: mamografía", RI+"mammo"), ("MedlinePlus: mamografía", ML+"mammography.html")],
"ultrasonido": [("RadiologyInfo: ultrasonido abdominal", RI+"abdominus"), ("RadiologyInfo: ultrasonido obstétrico", RI+"obstetricus")],
"densitometria": [("RadiologyInfo: densidad ósea (DEXA)", RI+"dexa"), ("MedlinePlus: densidad ósea", ML+"bonedensity.html")],
"laboratorio": [("MedlinePlus: pruebas de laboratorio", ML+"laboratorytests.html")],
}
# Tabla comparativa: cómo funciona, si usa rayos X, qué se ve mejor
TABLA = [("rayos-x", "Una toma con rayos X", "Sí", "Huesos y tórax"), ("tomografia", "Muchos cortes con rayos X", "Sí", "Hueso, órganos, sangrados y golpes"), ("angiotomografia", "Tomografía con contraste en la vena", "Sí", "Arterias y venas"), ("resonancia-magnetica", "Imán y ondas de radio", "No", "Cerebro, columna, ligamentos y músculo"), ("mastografia", "Rayos X con compresión de la mama", "Sí, dosis baja", "Mama"), ("ultrasonido", "Ondas de sonido", "No", "Embarazo, abdomen, pelvis y tiroides"), ("densitometria", "Rayos X de muy baja dosis", "Sí, dosis muy baja", "Mineral del hueso en cadera y columna"), ("laboratorio", "Muestra de sangre u orina", "No", "Cómo trabajan riñón, hígado, defensas y metabolismo")]
D_ = {x["slug"]: x for x in E}
D_["tomografia"]["faq"].insert(0, ("¿Tomografía y TAC son lo mismo?", "Sí. TAC quiere decir tomografía axial computarizada. En tu orden también puede venir como TC o escáner."))
_lug = f"{NEGOCIO['calle']}, colonia {NEGOCIO['colonia']}, Guadalajara"
for _s, _p in PREG.items():
    D_[_s]["faq"].append((_p[4], f"En PS&H Imagenología Laboratorio {_p[5]} en {_lug}. El precio depende de lo que pida tu orden: envía una foto por WhatsApp al {NEGOCIO['wa']} y te lo confirmamos antes de tu cita."))
FAQ[2:2] = [("¿Qué estudios hacen?", "Rayos X, tomografía axial multicorte, angiotomografía, resonancia magnética de campo abierto, mastografía, ultrasonido de alta definición, densitometría ósea y laboratorio clínico, todo en la misma dirección."),
("¿Cuál es el horario?", "; ".join(f"{h[0]}, {h[1].lower()}" for h in NEGOCIO["horario"]).capitalize() + ". Escríbenos antes de venir para confirmar tu cita.")]
