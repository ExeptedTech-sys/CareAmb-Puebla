# CareAmb · Ambulancias privadas en Puebla

Versión estática renovada — 24 de diciembre de 2026. Conserva las 12 páginas originales, sus rutas, llamadas, cotizador de WhatsApp, filtros, galería, preguntas frecuentes y navegación móvil. No requiere npm ni compilación.

## 1. Configura el dominio antes de subir

El archivo original apuntaba a la marca anterior; se retiró esa configuración para evitar que el nuevo sitio atribuya tráfico al dominio equivocado. No se conoce todavía el dominio de CareAmb.

1. Descomprime el ZIP. Abre `index.html` para revisar el sitio (para enlaces absolutos como los del error 404, usa el hosting).
2. Desde la carpeta del ZIP, abre una terminal con Python 3 y ejecuta `python configurar_dominio.py TU_DOMINIO_REAL` (en Windows también puedes usar `py configurar_dominio.py TU_DOMINIO_REAL`). Sustituye TU_DOMINIO_REAL por el dominio que ya compraste, sin rutas. El programa escribe `CNAME`, `sitemap.xml`, `robots.txt`, URLs canónicas, Open Graph y datos JSON-LD absolutos. Se probó en una copia aislada. No compra ni registra dominios. Si no tienes Python, solicita la configuración con el dominio real.
3. Sube todos los archivos web directamente a la raíz de tu repositorio GitHub Pages (no dentro de otra carpeta). No necesitas publicar este README ni `configurar_dominio.py`. Conserva `.nojekyll`. En Settings > Pages, configura Custom domain y Enforce HTTPS, además de los registros DNS exigidos por GitHub Pages.
4. Verifica que el dominio HTTPS abre correctamente, prueba teléfono y WhatsApp desde el celular y revisa todas las páginas.

## 2. SEO y migración

- Mantiene las rutas originales por servicio, encabezados, metadescripciones, enlaces internos, páginas regionales y JSON-LD. La página principal incluye búsquedas naturales para ambulancias privadas, particulares, rápidas, urgencias y traslados en Puebla; sin prometer tiempos fijos.
- Search Console: verifica la propiedad del dominio nuevo; envía `sitemap.xml` generado; inspecciona la página principal y las páginas de servicios. https://search.google.com/search-console/
- Si es un cambio de marca del mismo negocio, y controlas el dominio anterior, configura redirecciones permanentes HTTP 301 de cada URL anterior a su equivalente nueva. No redirijas todo al inicio. Usa el cambio de dirección de Search Console cuando corresponda. Si CareAmb es un negocio diferente, no transfieras señales ni reseñas de otro negocio. https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes
- Actualiza o crea el Perfil de Empresa de Google únicamente con la identidad real, datos de contacto, domicilio y horarios correctos. https://business.google.com/
- Nadie puede garantizar una posición orgánica específica. Publicar no equivale a indexar ni a estar en primer lugar. Los anuncios no compran posiciones orgánicas.

## 3. Verificación indispensable antes de publicar y anunciar

- Confirma el nombre legal completo (persona física o moral) del responsable de CareAmb y sustitúyelo en el aviso de privacidad; añade los datos identificativos y medios de contacto aplicables. Confirma el domicilio y cada teléfono heredado, incluido el 221 103 6006, 222 233 0085 y líneas regionales; verifica que operen para CareAmb. Confirma horarios, cobertura, servicios, unidades y equipo descritos.
- Acredita el derecho de uso de marca y fotografías, así como autorización de imagen de personas identificables y protección de datos de pacientes. Se conservaron las fotografías originales, ocultando rótulos físicos anteriores y reemplazando marcas de agua de publicidad por CareAmb. Se identifican como imágenes de referencia; no representan prueba de propiedad de las unidades. Reemplaza las que no tengas derecho a publicar y comprueba que no muestran pacientes identificables. Revisar manualmente posibles rótulos pequeños residuales. No utilices la imagen de referencia para afirmar propiedad o credenciales no verificadas.
- Confirma los requisitos sanitarios de la NOM-034-SSA3-2013, aviso de funcionamiento, responsable sanitario, licencias/autorizaciones cuando correspondan y el permiso de publicidad aplicable. No se inventaron números de permisos, certificaciones ni tiempos de llegada. Solicita revisión legal y sanitaria de los textos finales y acredita los datos antes de difundirlos. https://www.gob.mx/public/tramites/detalleTramite.xhtml?homoclave=COFEPRIS-02-001
- El aviso y términos se actualizaron como borradores operativos, no constituyen dictamen jurídico ni sustituyen las obligaciones del prestador.

## 4. Google Ads nuevo

Se ha integrado únicamente el contenedor nuevo GTM-MFFPJJ4H con medición opcional. No hay identificadores heredados ni una etiqueta AW de conversión directa. El sitio no transmite datos del cotizador a Google. Los enlaces de WhatsApp se generan en el navegador y se abren cuando el usuario decide continuar.

- Crea una campaña de Búsqueda para Puebla (y Tlaxcala si realmente prestas servicio allí). Ejemplos de palabras clave de frase/exacta: ambulancias privadas puebla, ambulancia particular puebla, ambulancia de urgencias puebla, ambulancia cerca de mí puebla, traslado en ambulancia puebla. Considera negativas según los servicios que no ofrezcas: empleo, vacantes, curso, juguete, venta de ambulancias, gratis. No excluyas búsquedas útiles sin revisar los términos reales.
- Usa anuncios informativos y claros: «Ambulancias privadas Puebla», «Consulta disponibilidad 24 h», «Solicita una cotización». Evita «llegamos en 5 minutos», «la mejor ambulancia», garantía médica, presión emocional o falsas certificaciones.
- El aviso de privacidad se ha actualizado y el contenedor se carga únicamente con consentimiento de medición. Revisa el aviso con el responsable legal antes de publicar. Para medir, usa atributos genéricos `data-careamb-action=contact_phone` y `data-careamb-action=contact_whatsapp`. No envíes texto de WhatsApp, URL con mensaje, servicio elegido, información de salud, domicilios, teléfono de clientes ni datos personales. Evita remarketing, Customer Match y conversiones mejoradas con datos de salud o de pacientes. Revisa si corresponde usar medición de llamadas desde anuncios; un clic no equivale a una llamada efectiva ni a un servicio contratado. No habilites etiquetas automáticas sin revisar qué transmiten.
- El nuevo anunciante debe verificar identidad comercial y cumplir las políticas; una cuenta nueva no debe usarse para eludir una suspensión anterior. Google decide la aprobación y publicación. https://support.google.com/adspolicy/answer/6020955?hl=es y https://support.google.com/adspolicy/answer/143465?hl=es

## 5. Pruebas realizadas

12 páginas revisadas mediante análisis HTML; referencias a archivos, imágenes, variantes `srcset` y anclas internas comprobadas. JSON-LD válido y sintaxis JavaScript verificada. Las páginas se renderizaron en Chromium con recursos originales incorporados para la prueba local (el entorno bloqueó la navegación HTTP); se comprobaron anchos 320, 390 y 1440 px sin desbordamiento horizontal, el filtro de servicios, el mensaje de cotización, la galería modal y el menú móvil. No se probó el dominio real, red de WhatsApp, llamadas telefónicas ni la revisión de Google Ads, porque no se facilitaron dominio ni cuenta. El material está preparado para configuración de publicación, no es una confirmación de autorización legal o de Google.

## 6. Actualización SEO + Ads
Títulos y metadescripciones diferenciados en nueve páginas comerciales, nuevas secciones de intención de búsqueda en cinco páginas y enlaces directos a Tlaxcala, urgencias y precios. Se mantienen rutas y fotografías. Catálogo de servicios en JSON-LD y señal genérica de contacto con medición externa opcional. Consulta GUIA_SEO_ADS.md y palabras_clave_ads.csv para preparar la publicación y campaña. No se conoce el dominio y no se ha publicado ni activado ninguna campaña.

## Actualización GTM y marca
Consulta GTM_CONVERSIONES.md. El nuevo logotipo se aplica en encabezado, pie y favicon; la versión completa queda en logo-careamb-completo.webp. El dominio sigue pendiente.
