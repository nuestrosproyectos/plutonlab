# Abrir plutonlab.es hoy: lo que tienes que hacer tú (Juan)

Claude no mete contraseñas, datos bancarios ni toca el dominio sin tu OK. Esto lo haces tú, en este orden.
Cada paso tarda 5-15 minutos. Cuando acabes uno, díselo a Claude y él sigue con su parte.

## 1. Guardar la tienda en tu cuenta de Shopify (5 min)
- Pide a Claude el enlace «Guardar la tienda» (caduca, él te da uno nuevo).
- Entra con tu cuenta de Shopify y elige el plan **Basic** (hoy: 3 días gratis y luego 1 €/mes durante 3 meses; después 24 €/mes pagando el año o 32 €/mes mes a mes).
- **Por qué:** sin esto no se pueden activar los pagos, ni poner la tienda en español del todo, ni subir los vídeos a Shopify.

## 2. Ajustes de la tienda (10 min) — en el panel de Shopify
- **Configuración → Tienda (General):** zona horaria **(GMT+01:00) Madrid**; formato de moneda «{{amount_with_comma_separator}} €».
- **Configuración → Idiomas:** idioma principal **Español** (así el aviso de cookies y el pago salen en español).
- **Configuración → Políticas:** pega los 5 textos de la carpeta `propuestas/legal/` (botón `<>` para pegar en HTML) después de rellenar los huecos [PENDIENTE].
- **Configuración → Privacidad del cliente:** activa el **banner de cookies** para España/UE.

## 3. Datos legales (los pide la ley para vender) — dáselos a Claude
- Nombre y apellidos o razón social, **NIF**, domicilio, **correo** de contacto y horario de atención.
- Tu tarifa real de envío (Correos/GLS/Packlink) para península, Baleares y Canarias.
- Lista completa de huecos: `propuestas/legal-informe.md`.

## 4. Cobros (15 min) — en el panel de Shopify
- **Configuración → Pagos → Shopify Payments:** rellena tus datos y la cuenta bancaria (esto lo haces tú, nunca Claude).
- Activa también **PayPal** y, si te interesa, **Bizum** (sale dentro de Shopify Payments en España).
- Activa el **modo de prueba** un momento: Claude hará una compra de prueba de cada línea y después lo quitas.

## 5. Envíos (5 min) — Claude lo puede dejar hecho si le das la tarifa
- 4,50 € península (provisional), **gratis desde 35 €**, Baleares/Canarias según tu tarifa.

## 6. Dominio plutonlab.es (el último paso, solo con tu OK)
- Claude te guía para apuntar el dominio de Wix a Shopify (Shopify → Configuración → Dominios → Conectar dominio existente; en Wix, cambiar los registros DNS que te diga Shopify).
- Antes, Claude carga las **124 redirecciones** de las direcciones viejas de Wix (`catalogo/redirecciones-301.csv`) para no perder Google.
- La web de Wix **no se borra**: se deja sin publicar un mes por si hay que volver atrás.

## 7. Píxeles de anuncios (cuando tengas las cuentas)
- Meta (Facebook/Instagram), TikTok y Google: se instalan con sus apps oficiales de Shopify en 5 minutos cada una.
  Necesitas tener creadas las cuentas de anuncios. Respetan el banner de cookies.

## 8. Cosas nuevas que salieron en la revisión final (7-dic tarde)
- **Velocidad:** en Configuración → Cuentas de clientes, desactiva «Iniciar sesión con Shop» si no lo vas a usar: añade unas 20 descargas a cada página.
- **Aviso de cookies:** al poner la tienda en español sale en español; ponlo en formato pequeño (barra abajo) para que no tape el precio en el móvil.
- **Plazos:** confirma con tu transportista que vale «1 día de taller + 2 de transporte, sin sábados ni domingos». Con eso, el último día para Nochebuena es el lunes 21 y para Reyes el jueves 31 de diciembre (antes de las 12:00).
- **Precios que se contradicen:** «Calcetines pareja animada» (10,95 €) y «Taza recuerdo de nuestra boda» usan la misma foto que los productos «con tu foto» (12,95 €). Decide: foto propia o mismo precio.
- **Promesas a confirmar:** «una persona revisa tu foto antes de imprimir» y «envío 4,50 € / gratis desde 35 €».
- Informe completo del crítico: `medicion/critico-fase4.md`.
