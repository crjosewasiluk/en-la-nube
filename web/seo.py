#!/usr/bin/env python3
"""Paso SEO de wayauy.com. Corre DESPUES de publicar.py y ANTES de `wrangler deploy`.

Trabaja solo sobre la carpeta ya armada (_build/wayauy). No toca los originales.
Uso:  python -I propuesta-sello/tools/seo.py [carpeta]
Se puede correr varias veces: la segunda pasada no cambia nada.
Si algo no esta donde se espera, termina con error y no escribe ningun archivo.
"""
import html, json, re, sys
from pathlib import Path

DOM = 'https://wayauy.com'
MARCA = 'Wasiluk Yasinsky'
SELLO = '<!-- seo -->'
MESES = {m: i + 1 for i, m in enumerate('enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split())}
MESES['setiembre'] = 9
esc = html.escape
WA = {'notarial': ('WhatsApp Notarial', 'https://wa.me/59898376873'), 'contable': ('WhatsApp Contable', 'https://wa.me/59895218191')}
LY = ('notarial', 'medallon-lorena-128.webp', 'Notarial · Esc. Lorena Yasinsky')
JW = ('contable', 'medallon-jose-128.webp', 'Contable · Cr. José Wasiluk')

# ── Portada: titulo, descripcion y H1 por idioma ──
PORTADAS = {
    'index.html': ('Escribanía y contador en Punta del Este y Maldonado',
        'Escribanía y estudio contable en Punta del Este y Maldonado. Compraventas, sucesiones, impuestos, sueldos y edificios. Escribana y contador en un mismo caso.',
        'Escribanía y estudio contable en Punta del Este y Maldonado'),
    'en/index.html': ('Notary and Accountant in Punta del Este, Uruguay',
        'Notary and accounting firm in Punta del Este, Uruguay. Property purchases, inheritances, companies, taxes and payroll. Service in English for non-residents.',
        'Notary and accounting firm in Punta del Este, Uruguay'),
    'pt/index.html': ('Escritório contábil e notarial em Punta del Este, Uruguai',
        'Escritório contábil e notarial em Punta del Este, Uruguai. Imóveis, sucessões, sociedades, impostos e folha de pagamento. Atendimento em português.',
        'Escritório contábil e notarial em Punta del Este, Uruguai'),
}

# ── Blog: titulo (sin marca) y descripcion para buscadores. Lo que no esta aca usa la regla general. ──
NOTAS = {
    'aguinaldo-diciembre-2026': ('Aguinaldo de diciembre 2026: cálculo y fecha', 'Cómo se calcula el aguinaldo de diciembre de 2026, qué partidas entran y hasta cuándo se paga: el plazo vence el 20 de diciembre.'),
    'asamblea-copropietarios-quorum-mayorias': ('Asamblea de copropietarios: quórum y mayorías', 'Quién puede convocar la asamblea de copropietarios, cuántos propietarios tienen que estar y qué mayoría pide la ley según lo que se decida.'),
    'asistente-cumplimiento-iva-dgi': ('Asistente de IVA de la DGI para NO CEDE', 'La DGI precarga ventas, compras y retenciones para calcular los anticipos de IVA. A quién alcanza, desde cuándo es obligatorio y qué revisar.'),
    'compraventa-vehiculo-uruguay': ('Compraventa de un vehículo en Uruguay', 'Qué documento se firma al comprar o vender un auto usado, qué controlar antes de pagar y por qué se inscribe en el Registro de Automotores.'),
    'donar-inmueble-usufructo-nuda-propiedad': ('Donar un inmueble en vida con usufructo', 'Cómo funciona la donación de un inmueble con reserva de usufructo en Uruguay, qué límites pone la ley y qué impuesto corresponde pagar.'),
    'facturacion-electronica-cfe': ('Facturación electrónica en Uruguay: qué es un CFE', None),
    'fondo-de-reserva-edificio': ('Fondo de reserva del edificio: para qué sirve', 'Qué dice la ley sobre el fondo de reserva en propiedad horizontal, quién fija el monto, quién decide su uso y qué mayorías se necesitan.'),
    'fraccionar-un-terreno': ('Fraccionar un terreno en Uruguay: los pasos', 'Pasos para fraccionar un terreno en Uruguay: autorización de la Intendencia, plano de mensura, superficies mínimas y escritura.'),
    'gastos-comunes-ph': ('Gastos comunes: qué incluyen y cómo se reparten', 'Qué entra en los gastos comunes de un edificio en propiedad horizontal y por qué cada unidad paga un monto distinto.'),
    'incorporar-edificio-propiedad-horizontal': ('Incorporar un edificio a propiedad horizontal', 'Requisitos para pasar un edificio a propiedad horizontal según el Decreto-Ley 14.261: superficies, plano, seguro y reglamento de copropiedad.'),
    'irpf-rentas-del-exterior-2026': ('IRPF por rentas del exterior: qué cambió en 2026', 'Qué rentas del exterior paga IRPF un residente fiscal uruguayo desde 2026, a qué tasa y cómo se paga: dividendos, intereses, alquileres y ventas.'),
    'iva-turistas-no-residentes-2026-2027': ('IVA cero para turistas: temporada 2026-2027', 'Quién accede al IVA cero para turistas no residentes hasta el 30 de abril de 2027, cómo se aplica y qué tiene que hacer el comercio.'),
    'liquidacion-de-sociedades': ('Liquidación de sociedades en Uruguay', 'Por qué cerrar una SA o SRL en DGI y BPS no alcanza: qué es la liquidación, qué pasos marca la ley y por qué intervienen escribana y contador.'),
    'personal-de-edificios-convenio-2026': ('Personal de edificios: convenio salarial 2026', 'Qué cambió para porteros, limpiadores y demás personal de edificios hasta 2029 y qué obligaciones tiene la copropiedad como empleadora.'),
    'poder-general-especial-apostilla': ('Poder general o especial en Uruguay', 'Diferencia entre poder general y poder especial, cuándo termina y qué hay que hacer si se firma o se usa en el exterior: la apostilla.'),
    'promesa-de-compraventa': ('Promesa de compraventa de inmuebles en Uruguay', 'Qué es la promesa de compraventa de un inmueble, qué tiene que decir y qué protección le da al comprador inscribirla en el Registro.'),
    'residencia-fiscal-uruguay': ('Residencia fiscal en Uruguay: requisitos', 'Cómo se obtiene la residencia fiscal en Uruguay: las causales que prevé la ley, cómo se acreditan y cómo se pide el certificado a la DGI.'),
    'salario-vacacional-licencia-anual': ('Salario vacacional y licencia: cómo se calculan', 'Cuántos días de licencia corresponden, cómo se calcula el jornal, cuándo se paga el salario vacacional y cómo se tratan ante BPS e IRPF.'),
    'sucesion-paso-a-paso': ('Sucesión en Uruguay paso a paso', 'Cómo se hace una sucesión en Uruguay: quién hereda si no hay testamento, qué pasos marca la ley, qué papeles reunir y cuánto es el ITP.'),
    'tax-holiday-regimen-impatriados-2026': ('Tax holiday en Uruguay: régimen de impatriados', 'Qué cambió la Ley 20.446 en el tax holiday para nuevos residentes fiscales y qué opciones hay según el año en que llegó a Uruguay.'),
    'testamento-tipos-uruguay': ('Testamento en Uruguay: tipos y requisitos', 'Qué tipos de testamento existen en Uruguay, qué requisitos tiene cada uno y qué parte de la herencia queda reservada a los herederos.'),
    'vencimientos-dgi-2027': ('Vencimientos DGI 2027: calendario de impuestos', 'Calendario de vencimientos de la DGI para 2027: cómo leerlo según el grupo de su empresa y las fechas clave para personas físicas.'),
}

# ── Paginas de servicio ──
SERVICIOS = [
 dict(ruta='escribania-maldonado', corto='Escribanía', cara=LY, wa=['notarial'],
  titulo='Escribanía en Maldonado y Punta del Este | Esc. Yasinsky', h1='Escribanía en Maldonado y Punta del Este',
  desc='Compraventas, promesas, poderes, certificación de firmas y sucesiones en Maldonado y Punta del Este. Consulte con la Esc. Lorena Yasinsky por WhatsApp.',
  resumen='La Esc. Lorena Yasinsky se ocupa de compraventas, sucesiones, poderes, sociedades y fraccionamientos en Maldonado y Punta del Este. Si el trámite también lleva impuestos, el contador trabaja sobre el mismo expediente.',
  cuerpo=[('Qué trámites hacemos', ['Compraventas y promesas de compraventa de inmuebles.', 'Sucesiones y testamentos.', 'Poderes generales y especiales.', 'Certificación de firmas y actas notariales.', 'Constitución, reforma y liquidación de sociedades.', 'Fraccionamientos y propiedad horizontal.', 'Contratos de arrendamiento, hipotecas y cancelaciones.']),
          ('Qué conviene traer a la primera consulta', ['Cédula o pasaporte de quienes van a firmar.', 'Para un inmueble: título de propiedad, plano y último recibo de Contribución Inmobiliaria.', 'Para una sucesión: partida de defunción y la lista de bienes que conozca.', 'Para un poder: los datos de la persona a quien se lo da y para qué lo necesita.']),
          ('Cómo trabajamos', 'Usted nos escribe por WhatsApp o por correo y nos cuenta el trámite. Le decimos qué papeles reunir y coordinamos una cita en Punta del Este, de lunes a viernes de 9 a 18. Si el caso tiene impuestos, el Cr. José Wasiluk los calcula antes de la firma.')],
  faq=[('¿Atienden sin cita previa?', 'No. Atendemos con cita previa, de lunes a viernes de 9 a 18, en Punta del Este. La cita se coordina por WhatsApp al 098 376 873 o por correo.'),
       ('¿Puedo hacer un trámite si no estoy en Uruguay?', 'En muchos casos sí, por medio de un poder. Si lo firma en el exterior, por lo general necesita apostilla o legalización para usarlo en Uruguay.'),
       ('¿Atienden en inglés y portugués?', 'Sí, atendemos consultas de no residentes en español, inglés y portugués.')],
  notas=['poder-general-especial-apostilla', 'promesa-de-compraventa', 'sucesion-paso-a-paso', 'testamento-tipos-uruguay', 'compraventa-vehiculo-uruguay']),
 dict(ruta='contador-punta-del-este', corto='Contador', cara=JW, wa=['contable'],
  titulo='Contador en Punta del Este y Maldonado | Cr. Wasiluk', h1='Contador en Punta del Este y Maldonado',
  desc='Contabilidad, IVA, IRAE, IRPF, sueldos y BPS para empresas y personas en Punta del Este y Maldonado. Consulte con el Cr. José Wasiluk por WhatsApp.',
  resumen='El Cr. José Wasiluk lleva la contabilidad, los impuestos y los sueldos de empresas, profesionales y particulares en Punta del Este y Maldonado.',
  cuerpo=[('Para empresas y unipersonales', ['Registros contables y balances.', 'IVA, IRAE e Impuesto al Patrimonio ante la DGI.', 'Liquidación de sueldos, aguinaldo y licencia.', 'Nómina, aportes y certificados ante el BPS.', 'Facturación electrónica.', 'Altas y bajas en DGI y BPS.']),
          ('Para personas', ['IRPF de trabajadores, profesionales y propietarios.', 'Impuestos por la venta o el alquiler de un inmueble.', 'Residencia fiscal y rentas del exterior.', 'Certificados ante organismos.']),
          ('Cómo es el trabajo de cada mes', 'Usted nos manda los comprobantes de compras y ventas, los estados de cuenta y las novedades del personal. Nosotros registramos, liquidamos y presentamos, y le avisamos qué tiene que pagar y cuándo.')],
  faq=[('¿Qué necesito para empezar?', 'Los datos y el RUT de la empresa, los comprobantes de compras y ventas del mes, los estados de cuenta bancarios y los datos del personal, si lo tiene.'),
       ('¿Pueden tomar la contabilidad de una empresa que ya funciona?', 'Sí. Primero revisamos la situación ante DGI y BPS y las últimas declaraciones, para saber en qué estado se recibe.'),
       ('¿Trabajan con unipersonales y monotributo?', 'Sí. Llevamos unipersonales y monotributos, y le decimos qué régimen le corresponde según su actividad y sus ingresos.')],
  notas=['vencimientos-dgi-2027', 'facturacion-electronica-cfe', 'salario-vacacional-licencia-anual', 'residencia-fiscal-uruguay', 'irpf-rentas-del-exterior-2026']),
 dict(ruta='administracion-edificios-punta-del-este', corto='Administración de edificios', cara=JW, wa=['contable'],
  titulo='Administración de edificios en Punta del Este', h1='Administración de edificios en Punta del Este',
  desc='Gastos comunes, sueldos del personal, fondo de reserva y rendición de cuentas de edificios en Punta del Este, con cada movimiento a la vista del copropietario.',
  resumen='Administramos edificios en propiedad horizontal: gastos comunes, pagos, personal y rendición de cuentas. Cada copropietario puede ver los movimientos del edificio y el estado de su unidad.',
  cuerpo=[('Qué incluye la administración', ['Liquidación mensual de gastos comunes.', 'Cobro de expensas y control de atrasos.', 'Pago a proveedores y al personal del edificio.', 'Sueldos y aportes al BPS de porteros y limpiadores.', 'Fondo de reserva.', 'Rendición de cuentas a la asamblea.']),
          ('Qué ve cada copropietario', ['El estado de cuenta de su unidad.', 'Cada gasto con su comprobante.', 'Los movimientos del edificio al día.', 'La información para la asamblea.']),
          ('Contador y escribana para el mismo edificio', 'Un edificio también necesita actos notariales, como la reforma del reglamento de copropiedad. El contador lleva los números y la escribana se ocupa de esa parte, sin que la comisión tenga que buscar otro profesional.')],
  faq=[('¿Qué papeles se necesitan para cambiar de administración?', 'El reglamento de copropiedad, las últimas actas de asamblea, los estados de cuenta, la lista de unidades y los datos del personal y de los proveedores.'),
       ('¿Cómo se reparten los gastos comunes?', 'En proporción al valor de cada unidad dentro del edificio. Esa proporción figura en el reglamento de copropiedad.'),
       ('¿También liquidan los sueldos del personal del edificio?', 'Sí. Liquidamos sueldos, aguinaldo y licencia, y presentamos la nómina ante el BPS.')],
  notas=['gastos-comunes-ph', 'fondo-de-reserva-edificio', 'asamblea-copropietarios-quorum-mayorias', 'personal-de-edificios-convenio-2026', 'incorporar-edificio-propiedad-horizontal']),
 dict(ruta='compraventa-inmuebles-uruguay', corto='Compraventa de inmuebles', cara=LY, wa=['notarial', 'contable'],
  titulo='Compraventa de inmuebles en Uruguay: papeles e impuestos', h1='Compraventa de inmuebles: papeles e impuestos',
  desc='Qué se firma, qué papeles se piden y qué impuestos se pagan al comprar o vender un inmueble en Uruguay. Escribana y contador en Punta del Este.',
  resumen='Comprar o vender una casa, un apartamento o un terreno lleva una parte notarial y una parte de impuestos. En el estudio, la escribana y el contador las resuelven juntos.',
  cuerpo=[('Los pasos', ['Estudio de los títulos y de los certificados del inmueble.', 'Promesa de compraventa, si el precio se paga en cuotas o falta algún trámite.', 'Cálculo de los impuestos de la operación.', 'Firma de la escritura de compraventa.', 'Inscripción en el Registro de la Propiedad.']),
          ('Qué papeles se piden', ['Título de propiedad y antecedentes.', 'Plano de mensura y cédula catastral.', 'Contribución Inmobiliaria e impuesto de Primaria al día.', 'Cédulas o pasaportes y estado civil de las partes.', 'Fecha y precio de la compra original y comprobantes de mejoras, para el IRPF de quien vende.']),
          ('Qué impuestos se pagan', 'El Impuesto a las Transmisiones Patrimoniales (ITP) lo pagan comprador y vendedor, y se calcula sobre el valor real de Catastro. Quien vende puede tener que pagar además IRPF o, si no es residente fiscal, IRNR. Conviene calcularlos antes de firmar la promesa.')],
  faq=[('¿Conviene revisar los papeles antes de pagar la seña?', 'Sí. Antes de entregar dinero conviene que la escribana estudie los títulos y los certificados, para saber si el inmueble tiene deudas, embargos o hipotecas.'),
       ('¿Para qué sirve inscribir la promesa?', 'Desde su inscripción en el Registro, la promesa de compraventa a plazos le da al comprador un derecho real sobre el inmueble y lo protege frente a terceros (Ley 8.733).'),
       ('¿Un extranjero puede comprar un inmueble en Uruguay?', 'Sí. Puede firmar en persona o por medio de un poder. Le indicamos qué documentos necesita según el país donde lo otorgue.')],
  notas=['promesa-de-compraventa', 'donar-inmueble-usufructo-nuda-propiedad', 'fraccionar-un-terreno', 'poder-general-especial-apostilla']),
 dict(ruta='abrir-empresa-uruguay', corto='Abrir una empresa', cara=JW, wa=['contable', 'notarial'],
  titulo='Abrir una empresa en Uruguay: SAS o unipersonal', h1='Abrir una empresa en Uruguay: SAS o unipersonal',
  desc='Diferencias entre unipersonal, monotributo y SAS, qué datos se necesitan y cómo se inscribe la empresa en DGI y BPS. Escribana y contador en Punta del Este.',
  resumen='Antes de inscribirse conviene elegir bien la forma. El contador compara los costos y los impuestos; la escribana redacta e inscribe la sociedad, si corresponde.',
  cuerpo=[('Las opciones más consultadas', ['<strong>Unipersonal.</strong> La abre una persona a su nombre. Es la forma más simple, pero esa persona responde con sus propios bienes.', '<strong>Monotributo.</strong> Es un régimen para actividades de reducida dimensión, con topes de ingresos y condiciones que se actualizan. Hay que verificar si su actividad entra.', '<strong>SAS.</strong> La sociedad por acciones simplificada (Ley 19.820) puede tener uno o varios accionistas, que responden hasta el monto de sus aportes.']),
          ('Qué datos se necesitan', ['Cédula y domicilio del titular o de los socios.', 'Actividad que va a realizar y facturación estimada.', 'Para una sociedad: nombre, objeto, capital, aporte de cada socio y quién la va a administrar.', 'Datos del personal, si va a contratar.']),
          ('Qué hace cada uno', 'La Esc. Lorena Yasinsky redacta el estatuto y lo inscribe. El Cr. José Wasiluk inscribe la empresa en DGI y BPS, comunica los beneficiarios finales al Banco Central cuando corresponde y después lleva la contabilidad.')],
  faq=[('¿Una sola persona puede tener una SAS?', 'Sí. La Ley 19.820 permite que la constituyan una o varias personas físicas o jurídicas. La excepción es la sociedad anónima, que no puede constituirla.'),
       ('¿Puedo empezar con una unipersonal y pasar a una SAS?', 'Sí, la reglamentación de la ley prevé la conversión de empresas unipersonales. Conviene revisar antes los impuestos y las deudas.'),
       ('Si la empresa no funciona, ¿alcanza con cerrarla en DGI y BPS?', 'Para una unipersonal, la clausura es el cierre. Una sociedad, en cambio, sigue existiendo hasta que se liquida.')],
  notas=['facturacion-electronica-cfe', 'liquidacion-de-sociedades', 'vencimientos-dgi-2027']),
]
# servicio principal que enlaza cada tema del blog
SERVICIO_DE = {'notarial': 'escribania-maldonado', 'contable': 'contador-punta-del-este', 'fiscal': 'contador-punta-del-este', 'edificios': 'administracion-edificios-punta-del-este'}
SERVICIO_NOTA = {'promesa-de-compraventa': 'compraventa-inmuebles-uruguay', 'donar-inmueble-usufructo-nuda-propiedad': 'compraventa-inmuebles-uruguay', 'fraccionar-un-terreno': 'compraventa-inmuebles-uruguay', 'liquidacion-de-sociedades': 'abrir-empresa-uruguay', 'facturacion-electronica-cfe': 'contador-punta-del-este'}
ENLACES_PORTADA = {'Compraventas y promesas': '/compraventa-inmuebles-uruguay/', 'Sucesiones y testamentos': '/blog/sucesion-paso-a-paso/', 'Sociedades: constitución y reformas': '/abrir-empresa-uruguay/', 'Poderes generales y especiales': '/escribania-maldonado/', 'Contabilidad y balances': '/contador-punta-del-este/', 'Unipersonales y monotributo': '/abrir-empresa-uruguay/', 'Administración de edificios (PH)': '/administracion-edificios-punta-del-este/'}


def cambiar(t, patron, nuevo, donde):
    t2, n = re.subn(patron, lambda m: nuevo, t, count=1, flags=re.S)
    if n != 1:
        raise SystemExit(f'SEO: no encontre {patron[:50]!r} en {donde}. No se escribio nada.')
    return t2


def cabeza(t, titulo, desc, donde):
    t = cambiar(t, r'<title>.*?</title>', f'<title>{esc(titulo)}</title>', donde)
    t = cambiar(t, r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(desc)}">', donde)
    t = cambiar(t, r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{esc(titulo)}">', donde)
    return cambiar(t, r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc(desc)}">', donde)


def ld(*d):
    return ''.join('<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', **x}, ensure_ascii=False).replace('</', '<\\/') + '</script>\n' for x in d)


def migas(*pasos):
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': DOM + r} for i, (n, r) in enumerate(pasos)]}


def recortar(s, tope=155):
    if len(s) <= tope:
        return s
    frases = re.match(r'.{70,%d}[.?!](?=\s)' % (tope - 1), s)
    return frases.group(0) if frases else s[:tope - 1].rsplit(' ', 1)[0].rstrip(',;:') + '…'


def titulo_nota(base):
    return f'{base} | {MARCA}' if len(base) + len(MARCA) + 3 <= 65 else base


def pie_servicios():
    return f'\n  <span class="pie__servicios">{SELLO}' + ' · '.join(f'<a href="/{s["ruta"]}/">{s["corto"]}</a>' for s in SERVICIOS) + '</span>'


def con_pie(t, donde):
    return cambiar(t, r'<footer class="pie"[^>]*>', re.search(r'<footer class="pie"[^>]*>', t).group(0) + pie_servicios(), donde)


def portada(t, clave):
    titulo, desc, h1 = PORTADAS[clave]
    t = cabeza(t, titulo, desc, clave)
    t = cambiar(t, r'<p class="rotulo rv">[^<]*</p>', f'<h1 class="rotulo rv">{SELLO}{esc(h1)}</h1>', clave)
    m = re.search(r'<h1 class="portada__titulo">(.*?)</h1>', t, re.S)
    if not m:
        raise SystemExit(f'SEO: no encontre el lema en {clave}. No se escribio nada.')
    t = t.replace(m.group(0), f'<p class="portada__titulo" style="margin:0">{m.group(1)}</p>', 1)
    if clave == 'index.html':
        for texto, ruta in ENLACES_PORTADA.items():
            t = cambiar(t, f'<li>{re.escape(texto)}</li>', f'<li><a href="{ruta}" style="color:inherit;text-decoration-thickness:1px;text-underline-offset:.2em">{texto}</a></li>', clave)
        t = con_pie(t, clave)
    return t


def leer_nota(t, slug):
    h1 = html.unescape(re.search(r'<h1>(.*?)</h1>', t, re.S).group(1))
    d, mes, a = re.search(r'nota__fecha">(\d+) de (\w+) de (\d{4})', t).groups()
    area = re.search(r'class="area area--(\w+)', t).group(1)
    return dict(slug=slug, h1=h1, fecha=f'{a}-{MESES[mes]:02d}-{int(d):02d}', area=area, desc=html.unescape(re.search(r'name="description" content="([^"]*)"', t).group(1)))


def nota(t, n, todas):
    base, desc = NOTAS.get(n['slug'], (n['h1'], None))
    desc = desc or recortar(n['desc'])
    ruta = f'/blog/{n["slug"]}/'
    autor = {'@type': 'Person', 'name': 'Lorena Yasinsky', 'jobTitle': 'Escribana'} if n['area'] == 'notarial' else {'@type': 'Person', 'name': 'José Wasiluk', 'jobTitle': 'Contador Público'}
    t = cabeza(t, titulo_nota(base), desc, ruta)
    t = cambiar(t, r'</head>', SELLO + '\n' + ld(
        {'@type': 'BlogPosting', 'headline': n['h1'], 'description': desc, 'datePublished': n['fecha'], 'inLanguage': 'es-UY', 'mainEntityOfPage': DOM + ruta, 'image': DOM + '/assets/compartir.jpg', 'author': autor, 'publisher': {'@type': 'Organization', 'name': 'Wasiluk Yasinsky & Asociados', 'url': DOM + '/', 'logo': DOM + '/assets/icono-192.png'}},
        migas(('Inicio', '/'), ('Novedades', '/blog/'), (n['h1'], ruta))) + '</head>', ruta)
    s = next(x for x in SERVICIOS if x['ruta'] == SERVICIO_NOTA.get(n['slug'], SERVICIO_DE.get(n['area'], 'contador-punta-del-este')))
    otras = [x for x in todas if x['area'] == n['area'] and x['slug'] != n['slug']][:2]
    lista = f'<li><a href="/{s["ruta"]}/">{esc(s["h1"])}</a></li>' + ''.join(f'<li><a href="/blog/{x["slug"]}/">{esc(x["h1"])}</a></li>' for x in otras)
    t = cambiar(t, r'<p class="nota__aviso">', f'<section class="nota__fuentes"><h2>Le puede servir</h2><ul>{lista}</ul></section>\n  <p class="nota__aviso">', ruta)
    return con_pie(t, ruta)


def pagina(molde, s, notas):
    ruta = f'/{s["ruta"]}/'
    t = molde.replace('../../', '/')
    t = cabeza(t, s['titulo'], s['desc'], ruta)
    t = cambiar(t, r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{DOM}{ruta}">', ruta)
    t = cambiar(t, r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{DOM}{ruta}">', ruta)
    t = cambiar(t, r'<meta property="og:type" content="[^"]*">', '<meta property="og:type" content="website">', ruta)
    t = cambiar(t, r'</head>', SELLO + '\n' + ld(
        {'@type': 'Service', 'name': s['h1'], 'description': s['desc'], 'url': DOM + ruta, 'areaServed': ['Punta del Este', 'Maldonado', 'Uruguay'], 'provider': {'@type': 'ProfessionalService', 'name': 'Wasiluk Yasinsky & Asociados', 'url': DOM + '/', 'telephone': '+598 98 376 873' if s['cara'] is LY else '+598 95 218 191', 'image': DOM + '/assets/compartir.jpg', 'address': {'@type': 'PostalAddress', 'addressLocality': 'Punta del Este', 'addressRegion': 'Maldonado', 'addressCountry': 'UY'}}},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in s['faq']]},
        migas(('Inicio', '/'), (s['h1'], ruta))) + '</head>', ruta)
    area, medalla, rotulo = s['cara']
    c = [f'<article class="nota">\n  <header class="nota__cabeza">\n    <span class="area area--{area}"><img src="/assets/{medalla}" alt="" width="28" height="28">{rotulo}</span>\n    <h1>{esc(s["h1"])}</h1>\n    <p class="nota__resumen">{esc(s["resumen"])}</p>\n  </header>\n  <div class="nota__texto">']
    for h, x in s['cuerpo']:
        c.append(f'<h2>{esc(h)}</h2>' + (f'<p>{esc(x)}</p>' if isinstance(x, str) else '<ul>' + ''.join(f'<li>{i}</li>' for i in x) + '</ul>'))
    c.append('<h2>Preguntas frecuentes</h2>' + ''.join(f'<h3>{esc(q)}</h3><p>{esc(a)}</p>' for q, a in s['faq']) + '</div>')
    porslug = {n['slug']: n for n in notas}
    c.append('<section class="nota__fuentes"><h2>Notas sobre este tema</h2><ul>' + ''.join(f'<li><a href="/blog/{x}/">{esc(porslug[x]["h1"])}</a></li>' for x in s['notas'] if x in porslug) + '</ul></section>')
    c.append('<p class="nota__aviso">Esta página es información general y no reemplaza el asesoramiento para su caso concreto.</p>')
    c.append('<aside class="nota__consulta"><p>Cuéntenos su caso.</p><div class="nota__consulta-acciones">' + ''.join(f'<a class="boton" href="{WA[w][1]}" rel="noopener" target="_blank">{WA[w][0]}</a>' for w in s['wa']) + '<a class="enlace-correo" href="mailto:estudiocontablenotarial@wayauy.com">o escríbanos por correo</a></div></aside>\n</article>')
    t = cambiar(t, r'<article class="nota">.*?</article>', '\n'.join(c), ruta)
    return con_pie(t, ruta)


def main():
    raiz = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / '_build' / 'wayauy'
    leer = lambda r: (raiz / r).read_text(encoding='utf-8')
    if SELLO in leer('index.html'):
        print('SEO: esta carpeta ya tenia el paso aplicado, no se cambio nada.')
        return
    slugs = sorted(p.parent.name for p in (raiz / 'blog').glob('*/index.html'))
    crudas = {s: leer(f'blog/{s}/index.html') for s in slugs}
    notas = sorted((leer_nota(crudas[s], s) for s in slugs), key=lambda n: n['fecha'], reverse=True)
    sal = {k: portada(leer(k), k) for k in PORTADAS}
    for n in notas:
        sal[f'blog/{n["slug"]}/index.html'] = nota(crudas[n['slug']], n, notas)
    ind = cabeza(leer('blog/index.html'), f'Novedades fiscales y notariales en Uruguay | {MARCA}', 'Notas claras sobre impuestos, DGI, BPS, trámites notariales y administración de edificios en Uruguay, con sus fuentes oficiales.', 'blog/')
    sal['blog/index.html'] = con_pie(ind, 'blog/')
    for s in SERVICIOS:
        sal[f'{s["ruta"]}/index.html'] = pagina(crudas[slugs[0]], s, notas)
    ultima = notas[0]['fecha']
    sal['sitemap.xml'] = cambiar(leer('sitemap.xml'), r'</urlset>', ''.join(f'  <url><loc>{DOM}/{s["ruta"]}/</loc><lastmod>{ultima}</lastmod></url>\n' for s in SERVICIOS) + '</urlset>', 'sitemap.xml')
    sal['llms.txt'] = cambiar(leer('llms.txt'), r'## Páginas\n', '## Páginas\n\n' + '\n'.join(f'- [{s["h1"]}]({DOM}/{s["ruta"]}/): {s["desc"]}' for s in SERVICIOS), 'llms.txt')
    for r, t in sal.items():
        p = raiz / r
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(t, encoding='utf-8', newline='\n')
    print(f'SEO: {len(notas)} notas, {len(PORTADAS)} portadas y {len(SERVICIOS)} paginas de servicio listas en {raiz}')


if __name__ == '__main__':
    main()
