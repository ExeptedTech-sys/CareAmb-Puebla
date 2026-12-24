# CareAmb — lanzamiento SEO y Google Ads

## Antes de publicar
Confirma dominio GoDaddy, teléfono 221 103 6006, domicilio, horarios, derechos de fotografías, cobertura, permisos sanitarios y publicitarios e identidad legal. No hay garantías de tiempos ni aprobación de anuncios.
1. Ejecuta `py configurar_dominio.py TU_DOMINIO_REAL` en Windows (o `python configurar_dominio.py TU_DOMINIO_REAL`). Genera CNAME, sitemap.xml, robots.txt y URLs absolutas. No uses un dominio ficticio. Usuario GitHub: exeptedtech-sys. GoDaddy: cuatro A para @: 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153; CNAME www: exeptedtech-sys.github.io. Conserva MX, NS y TXT de correo. Configura dominio y HTTPS en GitHub Pages. Sube archivos web a la raíz, incluida .nojekyll; no es necesario publicar .md, .csv o .py.
2. Verifica el dominio en https://search.google.com/search-console/ con TXT, envía sitemap.xml e inspecciona las páginas de inicio, urgencias, Tlaxcala, traslados y precio. Solicita indexación. Actualiza el perfil real en https://business.google.com/ sin crear bases inexistentes. Si es el mismo negocio y controlas el dominio anterior, migra cada ruta con redirección permanente; no transfieras reseñas de otro negocio. No hay garantía de indexación o posiciones hoy.
3. En https://ads.google.com/ crea una campaña de Búsqueda, objetivo clientes potenciales, anuncios responsivos y recurso de llamada. Configura Puebla y Tlaxcala, opción presencia (personas ubicadas o que frecuentan las zonas); empieza solo con búsqueda Google, sin Display. Ajusta horario al de atención real. Si el presupuesto es limitado, una campaña con cuatro grupos concentra los datos; si necesitas control por estado, separa campañas. No se conocen CPC ni volúmenes actuales.
4. Usa palabras_clave_ads.csv como lista de trabajo (no importación automática). Concordancias de frase y exacta. Negativas orientativas: empleo, vacantes, curso, juguete, venta de ambulancias, dibujo, simulador. Revisa términos reales antes de excluir. No excluyas automáticamente 911 o gratis sin evaluar intención.

## Anuncios para adaptar
Titulares: Ambulancias Privadas Puebla / Ambulancias en Tlaxcala / Central de Atención 24 h / Cotiza tu Traslado Médico / Consulta Disponibilidad / CareAmb Ambulancias.
Descripciones:
- Consulta disponibilidad de ambulancia particular en Puebla. Llama a CareAmb.
- Traslados médicos en Puebla y Tlaxcala. Cotiza por teléfono o WhatsApp.
- La central confirma ruta, unidad y costo antes de contratar. Consulta disponibilidad.
- Para solicitudes urgentes, llama a la central. En riesgo vital, marca 911.
Usa las páginas de destino del CSV y enlaces adicionales a urgencias, Tlaxcala, traslados y precio. Evita tiempos fijos, credenciales sin acreditar, tarifas inventadas o superioridad no comprobada.

## Conversiones y privacidad
Prioridad: llamadas efectivas con recursos y reportes de llamada, si disponibles en México y tu cuenta. Los clics no equivalen a llamadas ni servicios contratados. No grabes llamadas sin avisos/consentimientos pertinentes.
Los enlaces y el cotizador emiten `careamb:contact`; tras aceptar medición se envía exclusivamente el nombre genérico `careamb_contact_phone` o `careamb_contact_whatsapp` a dataLayer. El contenedor nuevo GTM-MFFPJJ4H se carga solo con aceptación. No se mide el 911. Consulta GTM_CONVERSIONES.md para activar etiquetas de conversión con los ID y etiquetas reales de Google Ads. No envíes texto, URL de WhatsApp, datos de formularios, ubicación, información personal o clínica, ni actives remarketing, Customer Match, conversiones mejoradas o importación de datos de pacientes. Revisa los datos enviados automáticamente (incluidos URL/referrer). Si no se puede evitar transmitir datos sensibles, no habilites la etiqueta.
Si existen conversiones verificadas y permitidas, considera maximizar conversiones. De lo contrario, considera maximizar clics con límite de CPC mientras validas resultados.

## Seguimiento
Revisa diariamente impresiones, términos, coste, llamadas válidas y cotizaciones; ajusta negativas y horarios. Search Console: consultas, CTR e indexación. Ads no compra posiciones orgánicas ni garantiza llamadas el mismo día.

## Referencias oficiales
https://developers.google.com/search/docs/essentials
https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl
https://support.google.com/google-ads/answer/9510373
https://support.google.com/google-ads/answer/1722038
https://support.google.com/google-ads/answer/2453991
https://support.google.com/adspolicy/answer/143465
https://support.google.com/google-ads/answer/7475709
