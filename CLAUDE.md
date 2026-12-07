# Proyecto Plutón Lab (plutonlab.es)

Habla siempre en español de España, sin tecnicismos. Juan dicta por voz: interpreta lo que quiso decir.
Preguntas de una en una, con una propuesta por defecto. Informes: panel visual delante, detalle detrás.
Pide OK a Juan antes de tocar la tienda en vivo, gastar dinero o créditos, comprar dominios o publicar.

## Qué es
Tienda de regalos personalizados por sublimación (camisetas, tazas, botellas, calcetines, hogar) hecha
en Wix. WhatsApp +34 672 856 915. Redes @plutonlab.es (Instagram, TikTok, Facebook) y YouTube @plutonlab.

## Archivos
- `00-PROYECTO.md` — resumen, decisiones y estado.
- `01-auditoria-web.md` — fallos encontrados el 7-dic-2026 (fichas 404, sin precios, peso 8 MB…).
- `02-PROMPT-mejora-web.md` — prompt maestro por fases.
- `investigacion/` — estudio de mercado España y caso de éxito de calcetines en Reino Unido.
- `medicion/registro.md` — cada cambio con su antes → después.
- Agentes en `.claude/agents/`: tecnico-tienda-pluton, disenador-tienda-pluton, creador-contenido-pluton,
  vigia-competencia-pluton, critico-tienda-pluton.

## Reglas
- Copias: la carpeta tiene historial de versiones (git). Tras cada cambio terminado, guardar copia con `git add -A`
  y `git commit` con un mensaje en español que diga qué cambió, y después `git push` al repositorio PÚBLICO de Juan
  github.com/nuestrosproyectos/plutonlab (lo pidió público el 7-dic-2026). El privado `plutonlab-tienda` (remoto
  «privado») queda solo de reserva. ANTES de cada copia, `git grep` para que no entre la dirección .myshopify.com
  de la tienda de prueba (mientras no esté guardada, da acceso a cambiarla y quedársela), ni tokens, enlaces de
  vista previa o de «guardar tienda», claves, contraseñas ni datos personales de Juan; si aparece, sustituirlo.
- Comprobar en navegador real antes de afirmar que algo falla o funciona.
- Nada de marcas ajenas (One Piece, Disney, Grinch, Flork…).
- Los productos personalizados no tienen derecho de desistimiento (art. 103.c TRLGDCU), pero sí garantía
  si llegan defectuosos: decirlo claro en la web.
