import streamlit as st
import random

# Configuración de la app
st.set_page_config(page_title="PoliDebate Arena", layout="centered")
st.title("🏛️ PoliDebate Arena")
st.markdown("### Debate con grandes pensadores políticos y gana puntos")

# Pensadores y sus respuestas predefinidas por tema
debates = {
    "Platón": {
        "democracia": [
            "La democracia es un sistema encantador que lleva a la anarquía. Solo los filósofos-reyes, educados en la verdad, deberían gobernar. ¿Por qué crees que el pueblo común está preparado para decidir?",
            "En mi República, la justicia se logra con una jerarquía natural. La democracia iguala a sabios e ignorantes. ¿Cómo defiendes esa igualdad?",
            "El gobierno debe reflejar el orden del alma. La democracia alimenta los deseos, no la razón. ¿Qué pruebas tienes de su éxito duradero?"
        ],
        "fin_justifica": [
            "El gobernante sabio actúa por el bien de la polis, no por medios inmorales. La virtud es el fin verdadero. ¿Crees que el engaño puede ser justo?",
            "En mi caverna, los hombres ven sombras. Un líder debe guiarlos a la luz, pero nunca con maldad deliberada."
        ],
        "propiedad": [
            "En la República ideal, los guardianes no poseen propiedad privada para evitar corrupción. La comunidad de bienes asegura la justicia. ¿Por qué insistes en la propiedad individual?"
        ]
    },
    "Nicolás Maquiavelo": {
        "democracia": [
            "La democracia es débil; los hombres son ingratos y volubles. Un príncipe fuerte mantiene el orden. ¿Crees que el pueblo no necesita un líder astuto?",
            "Es mejor ser temido que amado, si no se puede ser ambas cosas. La democracia genera facciones. ¿Cómo controlas eso?"
        ],
        "fin_justifica": [
            "Es preciso que un príncipe que quiera mantenerse aprenda a poder ser no bueno. El fin de mantener el estado justifica los medios. ¿Estás de acuerdo o eres ingenuo?",
            "Los hombres dudan menos en ofender a quien se hace amar que a quien se hace temer. ¿Negarías esto en política real?"
        ],
        "propiedad": [
            "La propiedad privada es esencial; los hombres pelean más por lo suyo que por lo del Estado. Tocar la propiedad genera odio eterno."
        ]
    },
    "Karl Marx": {
        "democracia": [
            "La democracia burguesa es una máscara de la dictadura del capital. Solo la dictadura del proletariado lleva al comunismo verdadero. ¿Cómo justificas el dominio de clase actual?",
            "El Estado es un comité ejecutivo de la burguesía. La verdadera democracia solo llega tras abolir las clases."
        ],
        "fin_justifica": [
            "La violencia es la partera de la historia. La revolución justifica cualquier medio para acabar con la explotación. ¿Prefieres mantener la opresión?"
        ],
        "propiedad": [
            "¡La propiedad privada debe ser abolida! Es el origen de la alienación y la explotación. ¡Proletarios del mundo, uníos!"
        ]
    },
    "John Locke": {
        "democracia": [
            "El gobierno debe basarse en el consentimiento de los gobernados. La democracia representativa protege los derechos naturales. ¿Estás de acuerdo?",
            "El pueblo tiene derecho a rebelarse contra un tirano que viola el contrato social."
        ],
        "fin_justifica": [
            "Los medios deben respetar los derechos naturales: vida, libertad y propiedad. Un fin bueno no justifica violarlos."
        ],
        "propiedad": [
            "La propiedad surge del trabajo propio. Mezclar tu trabajo con la naturaleza crea derecho. El gobierno debe protegerla."
        ]
    }
}

temas = {
    "democracia": "¿Es la democracia la mejor forma de gobierno?",
    "fin_justifica": "¿El fin justifica los medios en política?",
    "propiedad": "¿La propiedad privada es un derecho natural?"
}

# Estado de sesión
if "pensador" not in st.session_state:
    st.session_state.pensador = None
    st.session_state.tema = None
    st.session_state.ronda = 0
    st.session_state.historial = []
    st.session_state.puntos = 0
    st.session_state.debatiendo = False

# Selección inicial
if not st.session_state.debatiendo:
    st.session_state.pensador = st.selectbox("Elige tu oponente histórico", options=list(debates.keys()))
    st.session_state.tema = st.selectbox("Elige el tema del debate", options=list(temas.keys()), format_func=lambda x: temas[x])
    
    if st.button("¡Iniciar Debate!"):
        st.session_state.debatiendo = True
        st.session_state.historial = [f"**{st.session_state.pensador}**: {random.choice(debates[st.session_state.pensador][st.session_state.tema][:1])}"]
        st.rerun()

# Debate en curso
if st.session_state.debatiendo:
    st.write(f"**Debatiendo con {st.session_state.pensador}** sobre: {temas[st.session_state.tema]}")
    st.write(f"**Puntos acumulados**: {st.session_state.puntos} | Ronda: {st.session_state.ronda + 1}/5")
    
    # Mostrar historial
    for mensaje in st.session_state.historial:
        st.write(mensaje)
    
    # Input del usuario
    argumento = st.chat_input("Escribe tu argumento...")
    
    if argumento:
        st.session_state.historial.append(f"**Tú**: {argumento}")
        
        # Puntuación simple (palabras clave)
        keywords = ["razón", "libertad", "igualdad", "evidencia", "derechos", "justicia", "pueblo", "contrato"]
        st.session_state.puntos += 10 * sum(1 for kw in keywords if kw.lower() in argumento.lower())
        
        # Respuesta del pensador
        respuestas_posibles = debates[st.session_state.pensador][st.session_state.tema]
        respuesta = random.choice(respuestas_posibles)
        st.session_state.historial.append(f"**{st.session_state.pensador}**: {respuesta}")
        
        st.session_state.ronda += 1
        
        if st.session_state.ronda >= 5:
            st.session_state.debatiendo = False
            if st.session_state.puntos > 100:
                resultado = "¡Victoria! Convenciste (o al menos confundiste) a tu oponente."
            elif st.session_state.puntos > 50:
                resultado = "Empate honorable."
            else:
                resultado = "Derrota. Tu oponente domina el argumento."
            st.session_state.historial.append(f"**Fin del debate** - {resultado} | Puntos totales: {st.session_state.puntos}")
            st.session_state.historial.append("¡Logro desbloqueado: Debatedor Novato!")
        
        st.rerun()

    if st.button("Terminar y reiniciar"):
        st.session_state.clear()
        st.rerun()
