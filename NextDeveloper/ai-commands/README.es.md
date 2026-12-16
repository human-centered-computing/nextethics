# Comandos de IA de NextDeveloper

[Inglés: versión de referencia](README.md)

**Estado:** Murat Delen aprobó estos comandos de trabajo. No constituyen una decisión de NextCouncil ni autorización para desplegar en producción.

## Completado / Pendiente

**Activador:** «Bitenler kalanlar», «Completed / Remaining» o una petición equivalente.

Comprobar el estado y las pruebas disponibles. Dar un solo informe breve: **✅ Completado** (solo resultados verificados, una frase y enlace directo por elemento; distinguir localhost, pruebas y producción; preferir la página real de localhost a un puerto temporal) y **⏳ Pendiente** (qué falta, siguiente comprobación, decisiones necesarias y enlace a borrador o tarea sin darlos por verificados). Usar títulos breves y enlaces descriptivos. Evitar repeticiones, salidas de terminal, porcentajes inventados, datos privados y credenciales. No adivinar enlaces; indicar pruebas o despliegues que no se hicieron. El informe no aprueba, publica, fusiona ni despliega nada.

## Enviar a GitHub

**Activador:** «github gönder», sin «onaylı» ni «ön onaylı».

Enviar con push únicamente el cambio de alcance claro cuya publicación autorizó la persona competente, al repositorio y rama de trabajo correctos. Abrir o actualizar la PR si procede. **No fusionar en la rama predeterminada.** Excluir cambios ajenos, secretos y registros privados. Señalar un alcance ambiguo o protecciones que impidan el envío. Dar el enlace a la rama o PR; no desplegar.

## Enviar a GitHub con aprobación

**Activador:** «github gönder onaylı» o «github gönder ön onaylı».

Verificar la autorización explícita previa, los cambios exactos, el repositorio, la rama predeterminada y las operaciones permitidas. Publicar solo lo aprobado para envío y fusión. Reutilizar una PR o crear rama y PR específicas. Fusionar la revisión verificada por el procedimiento normal, una vez superadas las comprobaciones y revisiones obligatorias. Excluir cambios ajenos, secretos y datos privados; no eludir protecciones. Detenerse y explicar el impedimento si la autorización no cubre la acción, cambió el alcance o la revisión verificada, fallaron las pruebas o la fusión desplegaría sin esperarlo. Informar por separado del enlace a la PR, el resultado de la fusión y los impedimentos. Una fusión no autoriza producción.

## Mostrar en localhost

**Activador:** «localhost göster».

Aplicar el cambio preparado en el repositorio Git local responsable bajo `YERELDOSYA/Human Centered Computing/İLGİLİDOKÜMAN`, conservando los cambios del usuario. Ejecutar las comprobaciones, reconstruir la imagen local de Docker desde esa copia y actualizar solo los servicios locales afectados. Verificar la página o API y dar su enlace directo a localhost. Si falla, indicar qué lo impide; no presentar una página obsoleta ni un puerto temporal de comprobación. No enviar a GitHub, fusionar ni desplegar en producción.

## Propuestas sin aprobación ni vigencia

- **ND-PROP-001:** comparar la ruta esperada, los permisos, la disponibilidad y la acción principal de la interfaz. Una respuesta de salud o un 401 no demuestra que funcione el flujo. Indicar qué se desconoce y acompañar los colores con texto de estado.
- **ND-PROP-002:** mantener una sola etapa guardada del proyecto como referencia autorizada. Navegar o redactar borradores no cambia ni aprueba esa etapa; solo lo hace un guardado explícito, autorizado y consciente de la versión.
- **ND-PROP-003:** mantener unido el primer enmascaramiento a su comprobante de verificación. Editar solo una copia y conservar una sola vez cada token generado. Probar con datos sintéticos y nunca registrar datos reales.

## Dar un informe · `rapor ver`

Resumir el trabajo en tres partes: Terminado, Pendiente y Próximo paso. Enlazar los resultados verificados sin dar por terminado el próximo paso.

## Revisar aprobaciones

- `onay`: Mostrar solo las decisiones pendientes, una por una, con Aprobar, Rechazar y Aplazar. Indicar acción, alcance y destino. Esperar la respuesta.
- `onay listele`: Listar las decisiones pendientes sin registrar aprobación ni actuar.

Si la acción lo permite, usar una tarjeta breve con botones. Indicar acción, alcance, destino y consecuencia relevante. Separar aprobar, rechazar y aplazar sin omitir confirmaciones obligatorias.
