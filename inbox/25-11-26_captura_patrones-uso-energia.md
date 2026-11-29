# 25-11-26 — Patrones de uso de fibonacci (insumo para política de energía)

> Captura cruda devuelta por la sesión de voz (Clau) el 25-11, siguiendo el prompt
> de entrevista. Q1–Q6 volvieron como "sin dato" porque la sesión no tenía la
> transcripción; se completaron por chat el 29-11 (sección final, marcada).

**Lente(s):** P2 × P8

## Qué

1. Un día típico de trabajo: ¿a qué hora enciendo y a qué hora apago o dejo? -> sin dato (en contexto previo figura referencia a turnos diarios de 06:30–12:30, sin detalle explícito de encendido/apagado en esta captura)
2. ¿Cuántas horas al día la uso despierta y cuántas de esas desenchufada? -> sin dato (en contexto previo figura tiempo desenchufada variable, sin horas exactas)
3. La tapa: ¿cuántas veces al día la cierro y cuánto tiempo cada vez? -> sin dato
4. De noche: ¿la dejo durmiendo con tapa cerrada, la apago, o queda enchufada? -> sin dato
5. Cuando salgo: ¿la llevo? ¿en mochila? ¿cuántas horas fuera y en qué estado? -> sin dato (en contexto previo figura tránsito en mochila hasta 72h)
6. Carga: ¿espero a cierto % o la enchufo por rutina? ¿La cargo de noche? ¿El techo de 80 % me ha estorbado? -> sin dato (en contexto previo figura disparo manual al 20% y tope automático al 80%)
7. ¿Uso dock o monitores con la tapa cerrada? ¿Con qué frecuencia? -> "No, normalmente cuando tengo la tapa cerrada y estoy conectado al dock, pues desconecto todo porque no se suspende la computadora, las demás pantallas se quedan encendidas y activas, lo cual no me agrada. O sea, me gusta a mí que cuando cierre la tapa, pues todo se se suspenda como debería de."
8. ¿Hago sesiones largas de cómputo pesado desenchufada? -> "Normalmente no, pero quisiera poder hacerlo."
9. ¿Qué escenario quiero evitar: quedarme sin batería lejos del cargador, perder la sesión abierta, o repetir el reset de CMOS del 15-sep? -> "Pues de ser posible las tres que preguntas, pero la que más me preocupa es no volver a repetir el CMOS del 15 de septiembre. Eso es de lo que más me preocupa. Pero no perder la sesión abierta pues es otra cosa que me gustaría mucho conservar, pero prefiero que la sesión se cierre de manera limpia y ordenada para proteger la batería en caso de que se sobrepase un límite inferior de descarga, lo cual evitaría repetir el CMOS del 15 de septiembre. Ahora, quedarme sin batería lejos del cargador pues también es algo que me preocupa, es algo que no me gustaría que me sucediera. Sin embargo, pues si me llegase a pasar, en ese caso pues deberíamos entrar en el protocolo que estamos diseñando aparte, que tú no tienes que diseñar, sino que tú tienes que ceñirte a las indicaciones del último prompt."
10. ¿Cuántos días dormida debería aguantar sin que tenga que pensar en el cargador? -> "Al menos 24 horas. Pero de ser posible, me gustaría extender el rango lo máximo que se pueda."

## Derivados

* Horas dormida típicas: sin dato
* Horas despierto en batería: sin dato
* Frecuencia de mochila: sin dato
* ¿El techo de 80 % estorba?: sin dato
* Días dormida que pido: al menos 24 horas (1 día), extender el rango lo máximo posible

## Contradicciones o dudas abiertas

* Las preguntas 1 a 6 no cuentan con transcripción literal en esta conversación (solo referencias en el contexto previo) y se mantienen como "sin dato" sin inferir ni completar.
* En la respuesta 9 se menciona "el protocolo que estamos diseñando aparte" para cuando ocurra quedarse sin batería lejos del cargador.

## Completado por chat (29-11)

1. **Noche:** la deja con la tapa cerrada y desconectada de todo; rara vez apaga
   ("apagar lo considero más una acción de mantenimiento que de metodología de uso").
2. **Carga:** no carga de noche; espera el aviso del 20 % (se le olvida conectar), y una vez
   conectada trabaja en AC hasta cerrar la tapa o dejar de trabajar.
3. **Tapas al día:** 2–4 (derivado del CSV de `bat-sleep.csv`, no respondido en voz).
