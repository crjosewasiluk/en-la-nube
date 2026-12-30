"""Contenido de redes: 16/12/2026 al 31/01/2027.

Cada publicación: fecha (19:00 Montevideo), autor, formato, placas, texto e historias
(3 historias al día siguiente a las 13:00). Datos verificados en fuentes oficiales o
estudios profesionales; la fuente va al pie de cada texto.
"""

LORENA = "Esc. Lorena Yasinsky · Escribanía en Punta del Este · WhatsApp 098 376 873"
JOSE = "Cr. José Wasiluk · Contador en Maldonado y Punta del Este · WhatsApp 095 218 191"
AMBOS = ("Esc. Lorena Yasinsky · WhatsApp 098 376 873\n"
         "Cr. José Wasiluk · WhatsApp 095 218 191\n"
         "Wasiluk Yasinsky & Asociados · Punta del Este")

PUBLICACIONES = [
    # ------------------------------------------------------------------ DICIEMBRE
    {
        "id": "01-permiso-menor", "fecha": "2026-12-16", "autor": "lorena", "formato": "carrusel",
        "portada": ("Viajar con menores", "5 errores que te frenan en Migración"),
        "placas": [
            ("Usar un poder general", "Para el permiso de menor no se aceptan poderes ni autorizaciones de carácter general. Tiene que ser específico."),
            ("Llevar fotocopia de la cédula", "Aunque esté certificada por escribano, no se acepta. Se presentan las cédulas vigentes y en buen estado."),
            ("Un poder del exterior sin apostillar", "Tiene que estar legalizado o apostillado, traducido si corresponde y protocolizado por un escribano uruguayo."),
            ("Un certificado notarial vencido", "Si tiene más de 30 días, el escribano tiene que certificar que sigue vigente."),
            ("Dejarlo para el día del viaje", "El permiso dura hasta 1 año y puede servir para varios viajes. Sacalo antes de la temporada."),
        ],
        "texto": """¿Tu hijo sale del país este verano sin alguno de sus padres? Estos 5 errores te pueden dejar en Migración.

1. Usar un poder general. Para el permiso de menor no se aceptan poderes ni autorizaciones de carácter general.

2. Llevar fotocopia de la cédula certificada por escribano. No se acepta: hay que presentar las cédulas vigentes y en buen estado.

3. Traer un poder del exterior sin apostillar. Tiene que estar legalizado o apostillado, traducido si corresponde y protocolizado por un escribano uruguayo.

4. Usar un certificado notarial de más de 30 días sin que el escribano certifique que sigue vigente.

5. Dejarlo para último momento. El permiso dura hasta un año y puede cubrir más de un viaje. Migración sugiere mandar antes la documentación para revisarla.

¿Viajan este verano? Comentá VIAJO y te decimos qué necesitás en tu caso.

Fuente: Dirección Nacional de Migración, trámite "Permiso para menor de edad" (gub.uy).

{firma}

#PermisoDeMenor #Viajar #Escribania #PuntaDelEste #Uruguay""",
        "historias": [
            ("¿Viajás con tus hijos?", "Si sale del país sin alguno de sus padres, necesita permiso de menor."),
            ("Dato", "No se aceptan poderes generales ni fotocopias de cédula certificadas."),
            ("Lo sacamos antes de la temporada", "Mirá el último post o escribinos al 098 376 873."),
        ],
    },
    {
        "id": "02-alquiler-plataformas", "fecha": "2026-12-18", "autor": "jose", "formato": "reel",
        "portada": ("¿Alquilás por Airbnb o Booking?", "La DGI ya recibe esos datos"),
        "placas": [
            ("Desde el 1/7/2026", "Las plataformas que intermedian alquileres de inmuebles en Uruguay informan a la DGI cada trimestre. (Resolución DGI 1518/2026)"),
            ("Febrero 2027", "Los datos de julio a diciembre de 2026 se presentan en febrero de 2027."),
            ("El objetivo", "El plan de control de la DGI 2026-2027 usa esa información para detectar alquileres no declarados."),
            ("Si sos residente", "El alquiler paga IRPF: 12%. Si tus alquileres del año no superan 40 BPC, podés pedir la exoneración, con condiciones."),
            ("Si no sos residente", "Pagás IRNR. En alquileres turísticos de hasta 31 días la retención está suspendida: eso no te exime, lo tenés que declarar vos."),
        ],
        "texto": """¿Alquilás tu casa por Airbnb o Booking? Desde julio, la DGI recibe esos datos.

La Resolución DGI 1518/2026 obliga a las plataformas que intermedian alquileres de inmuebles ubicados en Uruguay a informar las operaciones a la DGI cada trimestre, desde el 1º de julio de 2026. Lo de julio a diciembre de 2026 se presenta en febrero de 2027.

Y no es casualidad: el Plan de Gestión del Cumplimiento Tributario 2026-2027 de la DGI prevé usar la información de las plataformas de intermediación turística para encontrar alquileres no declarados.

¿Qué te toca?
• Residente fiscal: el alquiler paga IRPF (12%). Si en el año tus alquileres no superan 40 BPC, podés pedir la exoneración, cumpliendo las condiciones.
• No residente: el alquiler paga IRNR. En alquileres turísticos de hasta 31 días la retención está suspendida (Decreto 309/024): no significa que no se pague, significa que lo tenés que declarar vos.

¿Alquilás en temporada? Escribinos y revisamos si lo estás declarando bien.

Fuentes: DGI, Boletín Informativo julio 2026; Plan de Gestión del Cumplimiento Tributario 2026-2027; Decreto 309/024.

{firma}

#Airbnb #AlquilerDeTemporada #DGI #PuntaDelEste #Uruguay""",
        "historias": [
            ("¿Alquilás por plataformas?", "Airbnb, Booking y otras ya informan tus alquileres a la DGI."),
            ("Cada trimestre", "Desde el 1/7/2026. Lo de 2026 se presenta en febrero 2027."),
            ("¿Lo estás declarando?", "Mirá el último reel o escribinos al 095 218 191."),
        ],
    },
    {
        "id": "03-contrato-temporada", "fecha": "2026-12-21", "autor": "lorena", "formato": "carrusel",
        "portada": ("Contrato de alquiler de temporada", "Lo que no puede faltar"),
        "placas": [
            ("Las partes y las fechas", "Nombre y documento de todos. Día y hora de entrada y de salida."),
            ("Precio y forma de pago", "Monto, moneda, cuándo se paga y cómo. Qué incluye: luz, agua, internet, limpieza."),
            ("El depósito", "Cuánto es, qué cubre y en qué plazo se devuelve."),
            ("Ocupantes e inventario", "Cantidad máxima de personas. Inventario firmado y con fotos al entrar."),
            ("Las reglas de la casa", "Mascotas, ruidos, fiestas, prohibición de subalquilar. Lo que no está escrito, se discute."),
        ],
        "texto": """Alquilás tu casa por la temporada. ¿Lo tenés por escrito?

El alquiler de temporada tiene reglas propias: en zonas turísticas, los contratos de hasta 120 días quedan fuera del régimen general de alquileres y el plazo de desalojo es de 15 días (Decreto-Ley 14.219, art. 28). Por eso el contrato es tu mejor respaldo.

Lo que no puede faltar:
1. Partes y fechas: nombre y documento de todos, día y hora de entrada y salida.
2. Precio y pago: monto, moneda, cuándo y cómo se paga, y qué incluye (luz, agua, internet, limpieza).
3. Depósito: cuánto, qué cubre y en qué plazo se devuelve.
4. Ocupantes e inventario: cantidad máxima de personas e inventario firmado con fotos.
5. Reglas de la casa: mascotas, ruidos, fiestas, prohibición de subalquilar.

Y si sos propietario o administrador, tené presente la Ley 20.352 de alojamiento turístico en inmuebles, que prevé una declaración jurada en el Registro de Operadores Turísticos del Ministerio de Turismo (su reglamentación todavía está pendiente).

¿Querés un modelo de contrato para tu casa? Escribinos.

Fuentes: Decreto-Ley 14.219, art. 28; Ley 20.352 (IMPO).

{firma}

#AlquilerDeTemporada #Contrato #Escribania #PuntaDelEste #Uruguay""",
        "historias": [
            ("¿Alquilás en temporada?", "Hacelo por escrito. Es tu respaldo si algo sale mal."),
            ("No olvides", "Depósito, inventario con fotos y cantidad máxima de ocupantes."),
            ("Te armamos el contrato", "Mirá el último post o escribinos al 098 376 873."),
        ],
    },
    {
        "id": "04-personal-temporada", "fecha": "2026-12-23", "autor": "jose", "formato": "carrusel",
        "portada": ("¿Tomás personal para la temporada?", "Lo que tenés que hacer"),
        "placas": [
            ("Alta en BPS antes", "En industria y comercio, hasta 10 días antes del ingreso y como máximo el mismo día. El seguro de accidentes (BSE), antes de empezar."),
            ("Contrato por escrito", "Con fecha de inicio y de fin. Es un contrato a plazo."),
            ("Mismos derechos", "El zafral tiene los mismos derechos que un permanente. Lo que no corresponde es la indemnización al terminar el plazo."),
            ("Al terminar", "Se paga aguinaldo proporcional, licencia no gozada y salario vacacional. Baja en BPS dentro de 5 días hábiles."),
            ("Feriados", "Si trabaja el 25/12 o el 1/1, ese día se paga doble."),
        ],
        "texto": """¿Tomás gente para la temporada? Esto es lo que tenés que hacer antes, durante y al final.

Antes: el alta en BPS. En industria y comercio se puede hacer desde 10 días antes del ingreso y hasta el mismo día. El seguro de accidentes de trabajo (BSE) se declara antes de empezar.

Durante: contrato por escrito, con fecha de inicio y de fin. El trabajador de temporada tiene los mismos derechos que uno permanente: aguinaldo, licencia, salario vacacional, descansos. Y ojo con los feriados: si trabaja el 25 de diciembre o el 1º de enero, ese día se paga doble.

Al final: se le paga el aguinaldo proporcional, la licencia que no gozó y el salario vacacional. Lo que no corresponde es la indemnización por despido cuando termina el plazo pactado. Si lo desvinculás antes, es otra historia. Y la baja en BPS se comunica dentro de 5 días hábiles.

¿Contratás este verano? Escribinos y te armamos el alta y el contrato.

Fuentes: BPS, Afiliación de trabajadores (GAFI); Ley 12.590 y Ley 16.805 (feriados pagos).

{firma}

#Temporada #Sueldos #BPS #PuntaDelEste #Uruguay""",
        "historias": [
            ("¿Contratás para el verano?", "El alta en BPS se hace antes de que empiece a trabajar."),
            ("Al terminar la temporada", "Aguinaldo, licencia y salario vacacional proporcionales."),
            ("Te armamos alta y contrato", "Mirá el último post o escribinos al 095 218 191."),
        ],
    },
    {
        "id": "05-cierre-ejercicio", "fecha": "2026-12-28", "autor": "jose", "formato": "carrusel",
        "portada": ("Cierre de ejercicio al 31/12", "La lista antes de brindar"),
        "placas": [
            ("Inventario físico", "Contá la mercadería al 31/12. Es la base del costo de ventas del año."),
            ("Bancos y tarjetas", "Conciliá cada cuenta con el extracto al 31/12."),
            ("Comprobantes completos", "Que estén todas las facturas electrónicas emitidas y recibidas del año."),
            ("Cuentas por cobrar", "Identificá las deudas incobrables y documentá las gestiones de cobro."),
            ("Socios y bienes", "Retiros y préstamos de socios, compras y ventas de activos fijos, todo documentado."),
        ],
        "texto": """Si tu empresa cierra el 31 de diciembre, lo que hagas esta semana se nota en el balance.

La lista antes de brindar:
1. Inventario físico. Contá la mercadería al 31/12: es la base del costo de ventas del año.
2. Bancos y tarjetas. Conciliá cada cuenta con el extracto al 31/12.
3. Comprobantes. Revisá que estén todas las facturas electrónicas emitidas y recibidas del año.
4. Cuentas por cobrar. Identificá las incobrables y guardá cómo intentaste cobrarlas.
5. Socios y bienes. Retiros y préstamos de socios, compras y ventas de activos fijos: todo con su respaldo.

Con esto el cierre sale más rápido y la declaración de IRAE se arma sobre números firmes.

¿Querés que lo revisemos juntos? Escribinos esta semana.

{firma}

#CierreDeEjercicio #Balance #Contador #PuntaDelEste #Uruguay""",
        "historias": [
            ("¿Cerrás el 31/12?", "Esta semana es la última para contar el inventario."),
            ("Checklist", "Inventario, bancos, facturas, incobrables y retiros de socios."),
            ("Lo revisamos juntos", "Mirá el último post o escribinos al 095 218 191."),
        ],
    },
    {
        "id": "06-antes-de-senar", "fecha": "2026-12-30", "autor": "lorena", "formato": "reel",
        "portada": ("Antes de señar una casa", "Lo que tenés que revisar"),
        "placas": [
            ("La seña no te hace dueño", "Pasás a serlo con la escritura de compraventa, que después se inscribe en el Registro."),
            ("¿Quién vende?", "Que el vendedor sea el titular y pueda vender. Se revisa el título."),
            ("Certificados registrales", "Muestran embargos, hipotecas o interdicciones sobre el inmueble y el vendedor."),
            ("Deudas del inmueble", "Contribución inmobiliaria al día y, si es propiedad horizontal, gastos comunes."),
            ("Todo por escrito", "Precio, plazo para escriturar y qué pasa con la seña si alguien se arrepiente."),
        ],
        "texto": """Encontraste la casa en Punta y te piden una seña. Antes de transferir, revisá esto.

La seña o reserva no te hace dueño. Pasás a serlo con la escritura de compraventa, que después se inscribe en el Registro de la Propiedad.

Antes de pagar:
1. Que el vendedor sea el titular y pueda vender. Se estudia el título.
2. Certificados registrales: muestran si hay embargos, hipotecas o interdicciones.
3. Deudas: contribución inmobiliaria al día y, si es propiedad horizontal, gastos comunes.
4. El documento de reserva tiene que decir precio, plazo para escriturar y qué pasa con la seña si alguien se arrepiente.

Y si el pago va a ser en cuotas, la promesa de compraventa se puede inscribir en el Registro (Ley 8.733) para protegerte frente a terceros.

¿Estás por señar? Escribinos antes, no después.

{firma}

#Compraventa #Seña #Escribania #PuntaDelEste #Uruguay""",
        "historias": [
            ("¿Estás por señar?", "La seña no te hace dueño. La escritura de compraventa, sí."),
            ("Antes de transferir", "Título, certificados registrales y deudas del inmueble."),
            ("Consultanos antes", "Mirá el último reel o escribinos al 098 376 873."),
        ],
    },
    # ------------------------------------------------------------------ ENERO
    {
        "id": "07-rentas-exterior", "fecha": "2027-01-04", "autor": "jose", "formato": "reel",
        "portada": ("¿Tenés inversiones afuera?", "2026 fue el primer año que pagan IRPF"),
        "placas": [
            ("Desde el 1/1/2026", "Los residentes fiscales pagan IRPF por ciertas rentas de capital del exterior. (Ley 20.446)"),
            ("Qué rentas", "Intereses, dividendos y ganancias de inversiones en el exterior, directas o a través de entidades."),
            ("La tasa", "12%. Puede ser 8% cuando retiene un agente en Uruguay."),
            ("Los anticipos", "Los del segundo semestre de 2026 se pagan en febrero de 2027. Si ya te retuvieron, no pagás anticipo."),
            ("Qué hacer ahora", "Juntá los estados de cuenta de 2026 de tus inversiones del exterior."),
        ],
        "texto": """Si sos residente fiscal en Uruguay y tenés inversiones afuera, 2026 fue el primer año en que esas rentas pagan IRPF.

Desde el 1º de enero de 2026 (Ley 20.446 y su reglamentación), el IRPF alcanza ciertas rentas de capital obtenidas en el exterior: intereses, dividendos y ganancias de inversiones, sea en forma directa o a través de entidades.

• Tasa general: 12%.
• La retención puede ser del 8% si un intermediario uruguayo custodia tus inversiones y te paga las rentas.
• Los anticipos de las rentas del segundo semestre de 2026 se pagan en febrero de 2027. Si un agente ya te retuvo, no pagás anticipo.

Qué hacer ahora: juntá los estados de cuenta de 2026 de tus cuentas e inversiones del exterior. Con eso vemos qué está alcanzado y cuánto corresponde.

¿Tenés inversiones afuera? Escribinos y lo revisamos.

Fuentes: Ley 20.446; DGI, "IRPF: Rentas del exterior"; EY Uruguay.

{firma}

#IRPF #RentasDelExterior #Impuestos #PuntaDelEste #Uruguay""",
        "historias": [
            ("¿Inversiones afuera?", "Desde 2026 sus rentas pagan IRPF en Uruguay."),
            ("Tasa", "12%, u 8% si retiene un agente en Uruguay."),
            ("Revisemos tu caso", "Mirá el último reel o escribinos al 095 218 191."),
        ],
    },
    {
        "id": "08-donacion-hijos", "fecha": "2027-01-06", "autor": "lorena", "formato": "carrusel",
        "portada": ("¿Regalarle una propiedad a tu hijo?", "Lo que tenés que saber antes"),
        "placas": [
            ("Es una donación", "Se hace por escritura pública ante escribano y se inscribe en el Registro."),
            ("Paga ITP", "La donación de un inmueble está gravada por el Impuesto a las Transmisiones Patrimoniales."),
            ("Los otros hijos", "Si la donación afecta la parte que la ley les reserva a los demás herederos, se puede reclamar después."),
            ("Adelanto o parte libre", "Conviene dejar claro si es un adelanto de herencia o va con cargo a la parte libre."),
            ("Podés reservarte el uso", "Podés donar la nuda propiedad y quedarte con el usufructo: seguir viviendo o alquilando."),
        ],
        "texto": """Día de Reyes: ¿y si el regalo es una propiedad? Antes de donarle un inmueble a un hijo, mirá esto.

1. Es una donación: se hace por escritura pública ante escribano y se inscribe en el Registro.

2. Paga impuesto: la donación de un inmueble está gravada por el ITP (Impuesto a las Transmisiones Patrimoniales).

3. Los otros hijos: si la donación afecta la parte que la ley les reserva a los demás herederos (la legítima), se puede reclamar cuando se abre la herencia.

4. Dejalo claro: en la escritura conviene decir si es un adelanto de herencia o va con cargo a tu parte libre.

5. Podés reservarte el uso: donás la nuda propiedad y te quedás con el usufructo, para seguir viviendo o alquilando mientras vivas.

¿Estás pensando en dejarle algo en vida a tus hijos? Escribinos y vemos la mejor forma.

Fuente: DGI, "Transmisión de inmueble mediante donación"; Código Civil.

{firma}

#Donacion #Herencia #Escribania #PuntaDelEste #Uruguay""",
        "historias": [
            ("¿Donar en vida?", "Se hace por escritura y paga ITP."),
            ("Ojo con los otros hijos", "Si se afecta su legítima, pueden reclamar después."),
            ("Te asesoramos", "Mirá el último post o escribinos al 098 376 873."),
        ],
    },
    {
        "id": "09-iva-turistas", "fecha": "2027-01-08", "autor": "jose", "formato": "carrusel",
        "portada": ("IVA cero para turistas", "Qué entra y cómo facturar"),
        "placas": [
            ("Hasta el 30/4/2027", "Los no residentes no pagan IVA en ciertas compras desde el 15/11/2026. (Decreto 271/026)"),
            ("Qué entra", "Gastronomía (restaurantes, bares), catering, fiestas y eventos, y alquiler de autos sin chofer."),
            ("Cómo paga", "Con tarjeta emitida en el exterior."),
            ("Si sos el comercio", "Facturás por el total, sin descuento. La rebaja la hace después la administradora de la tarjeta."),
            ("Ojo", "Facturá por separado lo que no entra en el beneficio."),
        ],
        "texto": """¿Tenés un restorán, un bar o alquilás autos en Punta? Hasta el 30 de abril hay IVA cero para turistas no residentes. Y no se factura como muchos creen.

El Decreto 271/026 extiende la reducción total del IVA para personas físicas no residentes en operaciones realizadas entre el 15 de noviembre de 2026 y el 30 de abril de 2027.

Qué entra:
• Servicios gastronómicos (restaurantes, bares, cafés).
• Catering, fiestas y eventos.
• Alquiler de vehículos sin chofer.

Condición: el turista paga el total con tarjeta emitida en el exterior, o con transferencia desde el exterior a través de una entidad de cobranza uruguaya.

Si sos el comercio: emitís el comprobante por el total, a consumo final y sin descuento. La rebaja la aplica después la administradora de la tarjeta. Y facturá por separado lo que no entra: si va todo junto, se pierde el beneficio.

¿Tenés dudas con tu facturación de temporada? Escribinos.

Fuentes: Decreto 271/026 (IMPO); DGI, comunicación del 6/11/2026.

{firma}

#IVA #Turismo #Temporada #PuntaDelEste #Uruguay""",
        "historias": [
            ("IVA cero para turistas", "Gastronomía, eventos y alquiler de autos, hasta el 30/4/2027."),
            ("Condición", "No residente que paga con tarjeta emitida en el exterior."),
            ("¿Tu comercio factura bien?", "Mirá el último post o escribinos al 095 218 191."),
        ],
    },
    {
        "id": "10-auto-usado", "fecha": "2027-01-11", "autor": "lorena", "formato": "reel",
        "portada": ("¿Comprás un auto usado?", "Cómo no heredar deudas ajenas"),
        "placas": [
            ("El vendedor es el titular", "El que vende tiene que figurar como titular en el SUCIVE."),
            ("Patente y multas al día", "Pedí el certificado SUCIVE antes de pagar."),
            ("Certificado registral", "Muestra si el auto tiene prendas o embargos."),
            ("Compraventa con escribano", "Con firmas certificadas, y se inscribe en el Registro de Automotores."),
            ("Cambio de titular", "Después se hace en la Intendencia. Si no, las multas le siguen llegando al anterior dueño."),
        ],
        "texto": """En verano se venden muchos autos. Si comprás uno usado, esto te evita heredar deudas ajenas.

1. Que el vendedor figure como titular en el SUCIVE.
2. Pedí el certificado SUCIVE: muestra si la patente y las multas están al día.
3. Pedí el certificado registral: muestra si hay prendas o embargos.
4. La compraventa va con firmas certificadas por escribano y se inscribe en el Registro de la Propiedad Mueble, sección Automotores.
5. Después, el cambio de titularidad en la Intendencia.

¿Y si vendés? Hasta que no se hace la transferencia seguís figurando como titular, y la patente y las multas te siguen llegando a vos.

¿Comprás o vendés un auto? Escribinos y lo hacemos seguro.

Fuentes: Dirección General de Registros; SUCIVE.

{firma}

#Auto #Compraventa #Escribania #PuntaDelEste #Uruguay""",
        "historias": [
            ("¿Auto usado?", "Antes de pagar, pedí el certificado SUCIVE."),
            ("¿Vendés?", "Hasta que no transferís, las multas te llegan a vos."),
            ("Lo hacemos seguro", "Mirá el último reel o escribinos al 098 376 873."),
        ],
    },
    {
        "id": "11-facturacion-electronica", "fecha": "2027-01-13", "autor": "jose", "formato": "carrusel",
        "portada": ("La DGI ve cada factura", "Lo que tenés que cuidar en 2027"),
        "placas": [
            ("Todos facturan electrónico", "Desde el 1/1/2025 son emisores electrónicos todos los contribuyentes de IVA, incluso IVA mínimo, salvo excepciones."),
            ("El 98%", "La facturación electrónica ya es el 98% de los comprobantes emitidos, según la DGI."),
            ("Cada CFE llega a la DGI", "Y se cruza con lo que declarás y con lo que informan terceros."),
            ("Puede inhibirte", "La DGI tiene un procedimiento para inhibir emisores de CFE con incumplimientos."),
            ("Qué cuidar", "Que el IVA declarado coincida con tus CFE y revisar las facturas que te emiten tus proveedores."),
        ],
        "texto": """Cada factura electrónica que emitís o recibís llega a la DGI. ¿Tus números coinciden?

• Desde el 1º de enero de 2025 son emisores electrónicos todos los contribuyentes de IVA, incluso los de IVA mínimo, salvo excepciones puntuales.
• La facturación electrónica ya es el 98% de los comprobantes que se emiten en Uruguay, según la DGI.
• El Plan de Gestión del Cumplimiento Tributario 2026-2027 apuesta a cruzar esa información con lo que informan terceros.
• Y la DGI tiene un procedimiento para inhibir a los emisores de CFE con incumplimientos.

Qué cuidar este año:
1. Que el IVA que declarás coincida con tus CFE.
2. Que todo lo que vendés tenga su comprobante, también en temporada.
3. Revisar las facturas que te emiten tus proveedores: si están mal, el problema también es tuyo.

¿Querés que revisemos tu facturación? Escribinos.

Fuentes: DGI, Facturación electrónica; Plan de Gestión del Cumplimiento Tributario 2026-2027 (Res. 2358/2026).

{firma}

#FacturaElectronica #DGI #Contador #PuntaDelEste #Uruguay""",
        "historias": [
            ("¿Tus números coinciden?", "Cada factura electrónica llega a la DGI."),
            ("Dato", "El 98% de los comprobantes ya son electrónicos."),
            ("Revisemos tu facturación", "Mirá el último post o escribinos al 095 218 191."),
        ],
    },
    {
        "id": "12-concubinato", "fecha": "2027-01-15", "autor": "lorena", "formato": "carrusel",
        "portada": ("Concubinato", "¿Cuándo conviene reconocerlo?"),
        "placas": [
            ("5 años", "La convivencia ininterrumpida de al menos 5 años genera derechos. (Ley 18.246)"),
            ("Reconocimiento judicial", "Fija la fecha de inicio de la unión y qué bienes se compraron con esfuerzo común."),
            ("Sociedad de bienes", "Con el reconocimiento nace una sociedad de bienes, como la sociedad conyugal, salvo que pacten otra cosa."),
            ("Bienes propios", "Lo que cada uno tenía antes y lo que recibe por herencia o donación."),
            ("Capitulaciones", "Pueden pactar separación de bienes. Así la sociedad de bienes no nace."),
        ],
        "texto": """¿Vivís en pareja hace años sin casarte? La ley igual te da derechos, pero hay que saber cómo funcionan.

1. Después de 5 años de convivencia ininterrumpida, la unión concubinaria genera derechos y obligaciones (Ley 18.246).

2. El reconocimiento judicial fija la fecha de inicio de la unión y qué bienes se compraron con esfuerzo o dinero común.

3. Con el reconocimiento nace una sociedad de bienes, que se rige como la sociedad conyugal, salvo que pacten otro régimen.

4. Son bienes propios lo que cada uno tenía antes y lo que recibe por herencia o donación.

5. Pueden firmar capitulaciones concubinarias con separación de bienes: así la sociedad de bienes no nace.

¿Por qué importa? Para comprar una casa, para una herencia, para una separación. Dejarlo claro evita problemas.

¿Tenés dudas con tu caso? Escribinos.

Fuente: Ley 18.246 de Unión Concubinaria (IMPO).

{firma}

#Concubinato #Familia #Escribania #PuntaDelEste #Uruguay""",
        "historias": [
            ("¿Vivís en pareja sin casarte?", "Con 5 años de convivencia, la ley te da derechos."),
            ("Se puede pactar", "Con capitulaciones, cada uno conserva lo suyo."),
            ("Consultanos tu caso", "Mirá el último post o escribinos al 098 376 873."),
        ],
    },
    {
        "id": "13-emprendimiento-temporada", "fecha": "2027-01-18", "autor": "jose", "formato": "reel",
        "portada": ("¿Abrís algo para la temporada?", "Monotributo, Literal E o IRAE"),
        "placas": [
            ("Monotributo", "Para emprendimientos chicos. Unipersonal: hasta 183.000 UI al año. Tiene límites de actividad."),
            ("Literal E", "Pequeña empresa con ventas de hasta 305.000 UI al año. Paga IVA mínimo y no paga IRAE."),
            ("Régimen general", "Si superás esos topes: IVA e IRAE como cualquier empresa."),
            ("En pesos", "La UI se actualiza todos los días: el tope en pesos cambia con ella."),
            ("Antes de abrir", "Elegí bien la forma: cambiarla después cuesta."),
        ],
        "texto": """¿Food truck, clases de surf, un puesto en la playa? Antes de abrir, elegí bien cómo vas a pagar impuestos.

• Monotributo: para emprendimientos de pequeña dimensión. Si sos unipersonal, el tope es 183.000 UI de facturación al año. Tiene condiciones sobre la actividad y el local.

• Literal E (pequeña empresa): hasta 305.000 UI de ventas al año. Paga IVA mínimo y no paga IRAE.

• Régimen general: si superás esos topes, IVA e IRAE como cualquier empresa.

La UI se actualiza todos los días, así que el tope en pesos se mueve. Y a esto se suman los aportes a BPS.

¿Vas a abrir algo este verano? Escribinos y vemos qué forma te conviene.

Fuentes: DGI; MIDES, Monotributo (información general).

{firma}

#Emprendedores #Monotributo #Impuestos #PuntaDelEste #Uruguay""",
        "historias": [
            ("¿Emprendés este verano?", "Monotributo, Literal E o régimen general."),
            ("Topes", "Monotributo unipersonal: 183.000 UI. Literal E: 305.000 UI."),
            ("Elegí bien desde el inicio", "Mirá el último reel o escribinos al 095 218 191."),
        ],
    },
    {
        "id": "14-garantias-alquiler", "fecha": "2027-01-20", "autor": "lorena", "formato": "carrusel",
        "portada": ("¿Alquilás desde marzo?", "Las garantías que se aceptan"),
        "placas": [
            ("CGN", "Servicio de Garantía de Alquileres del Estado. Inquilino y propietario pagan 3% mensual del alquiler."),
            ("ANDA", "Servicio de garantía con costo mensual de alrededor del 3% del alquiler."),
            ("BSE y aseguradoras", "Seguros de alquiler: el del BSE cubre hasta 36 veces el alquiler."),
            ("MVOT", "Fondo de Garantía de Alquiler, con tope de alquiler y un depósito inicial."),
            ("Depósito o fiador", "Depósito en garantía o un fiador con propiedad. El contrato tiene que decir cuál y qué cubre."),
        ],
        "texto": """Termina la temporada y empieza la búsqueda de alquiler anual. ¿Qué garantía vas a presentar?

Las más usadas:
1. CGN (Contaduría General de la Nación): Servicio de Garantía de Alquileres del Estado. Inquilino y propietario pagan una comisión mensual del 3% del alquiler.
2. ANDA: servicio de garantía con un costo mensual de alrededor del 3% del alquiler.
3. Seguros de alquiler: BSE y aseguradoras privadas. El del BSE cubre hasta 36 veces el alquiler (impagos, gastos comunes, daños).
4. MVOT, Fondo de Garantía de Alquiler: con tope de alquiler y un depósito inicial.
5. Depósito en garantía o fiador con propiedad.

Sea cual sea, el contrato tiene que decir qué garantía se presenta y qué cubre.

¿Alquilás o vas a alquilar? Escribinos y revisamos el contrato.

Fuentes: gub.uy (CGN y MVOT, garantía de alquiler); BSE; Montevideo Portal.

{firma}

#Alquiler #Garantia #Escribania #PuntaDelEste #Uruguay""",
        "historias": [
            ("¿Buscás alquiler anual?", "Prepará la garantía antes de encontrar la casa."),
            ("Opciones", "CGN, ANDA, seguros, MVOT, depósito o fiador."),
            ("Revisamos tu contrato", "Mirá el último post o escribinos al 098 376 873."),
        ],
    },
    {
        "id": "15-irpf-franjas", "fecha": "2027-01-22", "autor": "jose", "formato": "carrusel",
        "portada": ("¿Cuánto IRPF te descuentan?", "Las franjas se miden en BPC"),
        "placas": [
            ("La BPC", "Base de Prestaciones y Contribuciones. Se actualiza cada enero por decreto. En 2026: $ 6.864."),
            ("Mínimo no imponible", "Hasta 7 BPC por mes no se paga IRPF. En 2026: $ 48.048."),
            ("Las franjas", "10% hasta 10 BPC · 15% hasta 15 · 24% hasta 30 · 25% hasta 50 · 27% hasta 75 · 31% hasta 115 · 36% más."),
            ("Por franjas", "Cada tasa se aplica solo a la parte del sueldo que cae en esa franja, no a todo."),
            ("2027", "Cuando sale la BPC nueva, cambian los montos en pesos. Revisá tu recibo de febrero."),
        ],
        "texto": """¿Te descontaron más IRPF y no sabés por qué? Las franjas no están en pesos: están en BPC.

La BPC (Base de Prestaciones y Contribuciones) se actualiza cada enero por decreto. En 2026 fue $ 6.864.

• Hasta 7 BPC por mes no se paga IRPF (en 2026, $ 48.048).
• Después: 10% hasta 10 BPC, 15% hasta 15, 24% hasta 30, 25% hasta 50, 27% hasta 75, 31% hasta 115 y 36% por encima.

Cada tasa se aplica solo a la parte del sueldo que cae en esa franja, no a todo el sueldo.

Cuando sale la BPC del año, cambian los montos en pesos de cada franja. Revisá tu recibo de febrero.

¿Querés saber cuánto te corresponde? Escribinos.

Fuentes: BPS, Valores escalas IRPF 2026; Decreto 11/026.

{firma}

#IRPF #Sueldos #BPC #PuntaDelEste #Uruguay""",
        "historias": [
            ("¿Más IRPF en tu recibo?", "Las franjas se miden en BPC y cambian cada enero."),
            ("Mínimo no imponible", "7 BPC por mes. En 2026: $ 48.048."),
            ("Te lo calculamos", "Mirá el último post o escribinos al 095 218 191."),
        ],
    },
    {
        "id": "16-regularizar-antes-vender", "fecha": "2027-01-25", "autor": "lorena", "formato": "carrusel",
        "portada": ("¿Vas a vender después del verano?", "Regularizá antes"),
        "placas": [
            ("Lo construido vs. los planos", "Que lo que está hecho coincida con los planos aprobados por la Intendencia."),
            ("Ampliaciones sin permiso", "Un cuarto o un parrillero sin permiso pueden trabar la venta o el crédito del comprador."),
            ("Plano de mensura", "Que esté al día y coincida con la realidad del terreno."),
            ("Deudas al día", "Contribución inmobiliaria, tributos departamentales y, en PH, gastos comunes."),
            ("Empezá antes", "Regularizar lleva tiempo. Mejor tenerlo listo cuando aparezca el comprador."),
        ],
        "texto": """Muchos venden cuando termina la temporada. Si es tu caso, empezá a ordenar los papeles ahora.

1. Lo construido y los planos: lo que está hecho tiene que coincidir con lo aprobado por la Intendencia.
2. Ampliaciones sin permiso: un cuarto, un parrillero o un cerramiento sin regularizar pueden trabar la venta o el crédito hipotecario del comprador.
3. Plano de mensura: que esté al día y coincida con el terreno.
4. Deudas: contribución inmobiliaria y tributos al día; en propiedad horizontal, también los gastos comunes.
5. Empezá antes: regularizar lleva tiempo. Mejor tenerlo listo cuando aparezca el comprador.

¿Pensás vender? Escribinos y revisamos la documentación.

{firma}

#VenderCasa #Inmuebles #Escribania #PuntaDelEste #Uruguay""",
        "historias": [
            ("¿Vendés en marzo?", "Ordená los papeles ahora."),
            ("Lo que más traba una venta", "Construcciones que no coinciden con los planos aprobados."),
            ("Revisamos tu documentación", "Mirá el último post o escribinos al 098 376 873."),
        ],
    },
    {
        "id": "17-liquidacion-fin-temporada", "fecha": "2027-01-27", "autor": "jose", "formato": "reel",
        "portada": ("Termina la temporada", "¿Cuánto le pagás al que se va?"),
        "placas": [
            ("Ejemplo", "Sueldo nominal $ 40.000. Trabajó 3 meses: diciembre, enero y febrero."),
            ("Aguinaldo", "1/12 de lo ganado: $ 120.000 / 12 = $ 10.000."),
            ("Licencia", "1,66 días por mes trabajado: 5 días. $ 40.000 / 30 × 5 = $ 6.667."),
            ("Salario vacacional", "Equivale al líquido de esos días de licencia."),
            ("Indemnización", "No corresponde si termina el plazo pactado. Sí puede corresponder si lo despedís antes."),
        ],
        "texto": """Termina la temporada y se va tu empleado zafral. ¿Cuánto le tenés que pagar? Un ejemplo con números.

Sueldo nominal: $ 40.000 por mes. Trabajó 3 meses (diciembre, enero y febrero).

• Aguinaldo: 1/12 de lo ganado. $ 120.000 / 12 = $ 10.000.
• Licencia no gozada: 20 días por año, proporcional: 1,66 días por mes trabajado, 5 días. $ 40.000 / 30 × 5 = $ 6.667.
• Salario vacacional: equivale al monto líquido de esos días de licencia.
• Indemnización por despido: no corresponde si termina el plazo pactado. Puede corresponder si lo desvinculás antes.

Son montos nominales, antes de aportes. Y no te olvides: la baja en BPS dentro de 5 días hábiles.

¿Querés que te hagamos la liquidación? Escribinos.

Fuentes: MTSS; Ley 12.590.

{firma}

#Liquidacion #Temporada #Sueldos #PuntaDelEste #Uruguay""",
        "historias": [
            ("¿Se va tu zafral?", "Aguinaldo, licencia y salario vacacional proporcionales."),
            ("Ejemplo", "3 meses a $ 40.000: aguinaldo $ 10.000 y 5 días de licencia."),
            ("Te hacemos la liquidación", "Mirá el último reel o escribinos al 095 218 191."),
        ],
    },
    {
        "id": "18-preguntas-verano", "fecha": "2027-01-29", "autor": "ambos", "formato": "reel",
        "portada": ("Las 5 preguntas", "que más nos hicieron este verano"),
        "placas": [
            ("¿Mi hijo viaja con un poder general?", "No. Para el permiso de menor no se aceptan poderes generales."),
            ("¿La DGI ve mis alquileres de Airbnb?", "Sí. Desde julio de 2026 las plataformas informan cada trimestre."),
            ("¿Con la seña ya soy dueño?", "No. Recién con la escritura de compraventa, que después se inscribe."),
            ("¿El turista paga IVA en el restorán?", "Se le descuenta si es no residente y paga con tarjeta del exterior. Hasta el 30/4/2027."),
            ("¿Al zafral le toca aguinaldo?", "Sí, proporcional. Y licencia y salario vacacional."),
        ],
        "texto": """5 preguntas de verano, con respuesta corta. ¿Cuál te sirvió?

1. ¿Mi hijo puede viajar con un poder general? No. Para el permiso de menor no se aceptan poderes generales.

2. ¿La DGI ve mis alquileres de Airbnb? Sí. Desde julio de 2026 las plataformas informan cada trimestre.

3. ¿Con la seña ya soy dueño? No. Recién con la escritura de compraventa, que después se inscribe en el Registro.

4. ¿El turista paga IVA en el restorán? Se le descuenta si es no residente y paga con tarjeta emitida en el exterior. Hasta el 30 de abril de 2027.

5. ¿Al trabajador zafral le corresponde aguinaldo? Sí, proporcional. Y también licencia y salario vacacional.

¿Te quedó alguna pregunta? Dejala en los comentarios y la respondemos.

{firma}

#PreguntasFrecuentes #Escribania #Contador #PuntaDelEste #Uruguay""",
        "historias": [
            ("5 preguntas del verano", "Las respondimos en el último reel."),
            ("¿Te quedó alguna?", "Dejala en los comentarios o mandanos un mensaje."),
            ("Estamos todo el año", "098 376 873 · 095 218 191 · wayauy.com"),
        ],
    },
]

# Historias sueltas de fechas especiales (13:00).
HISTORIAS_FECHAS = [
    ("2026-12-24", "ambos", [("Felices fiestas", "Gracias por confiar en nosotros este año."),
                             ("Wasiluk Yasinsky & Asociados", "Lorena y José")]),
    ("2026-12-25", "jose", [("25 de diciembre", "Es feriado pago. Si tu empleado trabaja hoy, ese día se paga doble."),
                            ("Feliz Navidad", "Cr. José Wasiluk · 095 218 191")]),
    ("2026-12-31", "ambos", [("Último día del año", "Si tu empresa cierra hoy, contá el inventario."),
                             ("Nos vemos en 2027", "Wasiluk Yasinsky & Asociados")]),
    ("2027-01-01", "ambos", [("Feliz 2027", "Que este año tus papeles estén en orden."),
                             ("1º de enero", "Es feriado pago: si se trabaja, se paga doble.")]),
]
