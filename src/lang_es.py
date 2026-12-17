# Spanish (es) texts. Imported by build.py.
def make(CO):
    t = dict(
        operated_by="Operado por", cta_short="Presupuesto",
        st150="vehículos en nuestra red de socios",
        fs_trip="Datos del viaje", fs_contact="Sus datos de contacto",
        contact_p="Escríbanos un correo o llámenos, o solicite un presupuesto en línea y le responderemos, normalmente en un día laborable.",
        company_link="Datos de la empresa",
        dest_ams="Ámsterdam", dest_par="París", dest_muc="Múnich", dest_ven="Venecia", dest_spl="Split",
        dest_beg="Belgrado", dest_buc="Bucarest", dest_vil="Vilna", dest_gda="Gdansk", dest_ber="Berlín",
        chip_dirs="Viajes en todas las direcciones",
        map_fleet="Red de socios en toda Eslovaquia",
        chip_fleet="Más de 150 vehículos en toda Eslovaquia",
        about_fleet="Gracias a nuestra red de transportistas asociados en toda Eslovaquia, su viaje puede empezar cerca de donde está su grupo.",
        f0_d="Más de 150 vehículos asociados en toda Eslovaquia, cerca de su punto de recogida.",
        f0_t="Red de socios en todo el país",
        chip_cities="ciudades", chip_countries="países", chip_hq="Sede en Bratislava",
        net_eyebrow="Nuestra red", net_h2="De Eslovaquia a toda Europa.",
        net_p="Con nuestra red de transportistas asociados en toda Eslovaquia, llevamos grupos en todas las direcciones – norte, sur, este y oeste – por toda Europa.",
        city_prg="Praga", city_vie="Viena", city_bts="Bratislava", city_bud="Budapest", city_krk="Cracovia",
        meta_title="SGT – Slovakia Group Transport | Transporte de grupos en Europa Central",
        meta_desc="Alquiler de autocares, autobuses, minibuses, furgonetas, coches VIP y limusinas con conductor, traslados al aeropuerto y circuitos de varios días para agencias de viajes, DMC y clientes corporativos en Europa Central.",
        nav_services="Servicios", nav_about="Quiénes somos", nav_contact="Contacto", cta_quote="Solicitar presupuesto",
        hero_eyebrow="Red de socios en toda Eslovaquia · Operamos en toda Europa",
        h1a="Transporte de grupos fiable en toda Europa", h1b="Central",
        hero_p="Alquiler de autocares, autobuses, minibuses, furgonetas, coches VIP y limusinas con conductor, traslados al aeropuerto y circuitos de varios días para agencias de viajes, DMC y clientes corporativos.",
        btn_services="Nuestros servicios", alt_hero="Autocar, furgoneta y coche ejecutivo",
        f2_t="Transporte de grupos", f2_d="Soluciones flexibles para grupos de cualquier tamaño.",
        f3_t="Por toda Europa", f3_d="Transporte fiable en toda la región.",
        f4_t="Fiables y organizados", f4_d="Un solo socio, coordinación y asistencia completas.",
        svc_eyebrow="Nuestros servicios", svc_h2="Transporte, sin complicaciones.",
        s1_t="Alquiler de autocares", s1_d="Transporte cómodo y flexible para grupos grandes.",
        s2_t="Minibuses y furgonetas", s2_d="Ideal para grupos más pequeños e itinerarios flexibles.",
        s3_t="Coches VIP y limusinas", s3_d="Coches ejecutivos y limusinas para VIP, delegaciones e invitados especiales.",
        s4_t="Traslados al aeropuerto", s4_d="Traslados fiables desde y hacia los principales aeropuertos de la región.",
        about_eyebrow="Quiénes somos", about_h2="Un socio para cada viaje.",
        about_p1="Slovakia Group Transport organiza el transporte de grupos en Europa Central para agencias de viajes, receptivos (DMC) y clientes corporativos.",
        about_p2="Tanto si se trata de un traslado al aeropuerto como de un circuito de varios días por varios países, tendrá una sola persona de contacto desde la primera consulta hasta el último kilómetro.",
        about_cta="Planifique su viaje",
        st1="pasajeros por vehículo, de coches VIP a autocares",
        st2="coordinación durante su transporte",
        st3="de Eslovaquia a cualquier destino de Europa",
        st4="persona de contacto para todo el viaje",
        q_eyebrow="Solicitar presupuesto", q_h2="Cuéntenos sobre su viaje.",
        q_p="Rellene los datos y le enviaremos una oferta a medida, normalmente en un día laborable.",
        step1_t="Envíe su solicitud", step1_d="Ruta, fechas y tamaño del grupo.",
        step2_t="Reciba una oferta", step2_d="Opciones de vehículo y un precio claro.",
        step3_t="Confirme y viaje", step3_d="Nosotros nos ocupamos del resto.",
        trip_type="Tipo de viaje", one_way="Solo ida", ret="Ida y vuelta", multi="Varios días",
        service="Servicio", select_service="Seleccione un servicio", not_sure="Aún no lo sé – asesórenme",
        pickup="Lugar de recogida", pickup_ph="p. ej. Aeropuerto de Viena",
        dest="Destino", dest_ph="p. ej. Bratislava, hotel …",
        dep_date="Fecha de salida", pick_time="Hora de recogida", ret_date="Fecha de regreso / fin",
        pax="Pasajeros", pax_ph="p. ej. 45",
        notes="Itinerario y observaciones", notes_ph="Paradas, equipaje, requisitos especiales, presupuesto…",
        name="Nombre y apellidos", company="Empresa", email="Correo electrónico", phone="Teléfono",
        gdpr_a="Entiendo que mis datos personales se tratarán para preparar un presupuesto, según la", gdpr_b=".",
        required="obligatorio", send="Enviar solicitud",
        contact_eyebrow="Contacto", contact_h2="Póngase en contacto.", office="Oficina",
        address="Čerešňová 1677/13, 900 41 Rovinka, Eslovaquia", register="",
        terms="Condiciones generales", privacy="Política de privacidad", cookies="Política de cookies",
        rights="Todos los derechos reservados.", close="Cerrar",
    )
    rows = "".join(f"<tr><td>{l}</td><td>{v}</td></tr>" for l, v in [
        ("Razón social", CO["legal"]), ("Domicilio social", t["address"]), ("N.º de identificación (IČO)", CO["ico"]),
        ("NIF-IVA (IČ DPH)", CO["icdph"]), ("Registro mercantil", ""), ("Correo electrónico", CO["email"]), ("Teléfono", CO["phone"])])
    js = dict(
        sending="Enviando…", send="Enviar solicitud",
        err_fill="Rellene correctamente todos los campos obligatorios.",
        err_cfg="El formulario aún no está conectado: añada su clave de acceso de Web3Forms en FORM_CONFIG.",
        err_send=f"Lo sentimos, no se pudo enviar la solicitud. Inténtelo de nuevo o escríbanos a {CO['email']}.",
        thanks="¡Gracias, %s!", sent="Su solicitud ha sido enviada. Le responderemos pronto a %s.",
        legal=dict(
            company=["Datos de la empresa", f"<table class='cotable'>{rows}</table>"],
            terms=["Condiciones generales", "<p>Inserte aquí sus condiciones generales o enlace a un documento PDF.</p>"],
            privacy=["Política de privacidad", None],
            cookies=["Política de cookies", "<p>Este sitio web no utiliza cookies de seguimiento ni de marketing. Su navegador solo puede almacenar datos técnicamente necesarios.</p>"],
        ),
    )
    t["js"] = js
    return t

PRIVACY_ES = """
<p><b>1. Responsable.</b> El responsable del tratamiento de sus datos personales es {legal}, con domicilio en {address}, n.º de identificación (IČO): {ico}, que gestiona la marca SGT – Slovakia Group Transport. Contacto en materia de protección de datos: {email}.</p>
<p><b>2. Qué datos tratamos.</b> Los datos que introduce en el formulario de solicitud: nombre y apellidos, empresa, correo electrónico, teléfono y datos del viaje (ruta, fechas, número de pasajeros, observaciones).</p>
<p><b>3. Finalidad y base jurídica.</b> Tratamos los datos únicamente para preparar y enviar un presupuesto y para comunicarnos sobre su solicitud. La base jurídica es la aplicación de medidas precontractuales a petición suya (art. 6.1.b RGPD). En el caso de representantes de clientes empresariales, también nuestro interés legítimo en la comunicación comercial (art. 6.1.f RGPD). No utilizamos los datos con fines de marketing sin su consentimiento específico.</p>
<p><b>4. Destinatarios.</b> Los datos pueden ser tratados por nuestros encargados: Web3Forms, que entrega el formulario, y el proveedor de nuestro buzón de correo. Si su solicitud se convierte en un pedido, facilitamos los datos necesarios del viaje al transportista de nuestra red de socios que realiza el transporte. También podemos comunicar datos a las autoridades cuando la ley lo exija.</p>
<p><b>5. Transferencias fuera de la UE.</b> Algunos proveedores pueden tratar datos en EE. UU. Estas transferencias se basan en el Marco de Privacidad de Datos UE-EE. UU. o en las cláusulas contractuales tipo de la Comisión Europea.</p>
<p><b>6. Conservación.</b> Las solicitudes que no dan lugar a un pedido se eliminan en un plazo máximo de 24 meses. Si celebramos un contrato, conservamos los datos durante el plazo exigido por la normativa contable y fiscal.</p>
<p><b>7. Sus derechos.</b> Tiene derecho de acceso, rectificación, supresión, limitación del tratamiento, portabilidad y derecho a oponerse al tratamiento basado en el interés legítimo. Envíe su solicitud a {email}. También puede presentar una reclamación ante la Oficina de Protección de Datos Personales de la República Eslovaca (dataprotection.gov.sk).</p>
<p><b>8. Facilitar los datos</b> es voluntario, pero sin ellos no podemos preparar un presupuesto. No realizamos decisiones automatizadas ni elaboración de perfiles.</p>
<p><b>9. Cookies.</b> Este sitio web no utiliza cookies de seguimiento ni de marketing.</p>
"""
