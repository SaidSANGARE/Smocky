import streamlit as st
from core.orchestrator import SmockyOrchestrator

st.set_page_config(page_title="SMOCKY | Cyber Copilot", page_icon="🛡️", layout="wide")

st.markdown("""
<style>
:root { --ink:#182230; --muted:#657386; --line:#e6eaf0; --accent:#2463eb; }
.block-container { max-width: 1180px; padding-top: 2rem; }
.hero { padding: 1.5rem 1.7rem; border:1px solid var(--line); border-radius:18px;
        background:linear-gradient(120deg,#ffffff,#f4f7fb); }
.hero h1 { margin:0; color:var(--ink); letter-spacing:-.04em; }
.hero p { color:var(--muted); margin:.35rem 0 0; }
.small-label { color:var(--muted); font-size:.82rem; font-weight:600; text-transform:uppercase; letter-spacing:.08em; }
div[data-testid="stChatMessage"] { border:1px solid var(--line); border-radius:14px; }
</style>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = [{
        "role": "assistant",
        "content": "Bonjour. Je suis SMOCKY, ton copilote cyber défensif. Décris ta situation, ton environnement et ce que tu as déjà observé. Je te guiderai étape par étape."
    }]
if "mission" not in st.session_state:
    st.session_state.mission = "demo-windows-auth"

with st.sidebar:
    st.markdown("## 🛡️ SMOCKY")
    st.caption("Cybersecurity Operational Copilot")
    st.divider()
    st.markdown("**Espace de travail**")
    st.selectbox("Scénario partagé", [
        "demo-windows-auth", "demo-linux-logs", "demo-ransomware"
    ], key="mission")
    st.info("Démo publique : utilise uniquement des données fictives. Ne dépose aucun journal réel, secret ou donnée personnelle.")
    st.markdown("**Capacités**")
    st.markdown("- SOC & investigation\n- DFIR & chronologie\n- Commandes guidées\n- Matrice IA / humain\n- Rapports structurés")
    st.divider()
    st.caption("Prototype gratuit • Mode déterministe • Aucune API requise")

st.markdown("""
<div class="hero">
  <div class="small-label">Cybersecurity operational copilot</div>
  <h1>SMOCKY</h1>
  <p>Analyse et propose. L'humain vérifie et décide.</p>
</div>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)
c1.metric("Mode", "Déterministe", "Sans clé API")
c2.metric("Exécution", "Guidée", "Aucune action système")
c3.metric("Gouvernance", "Human-in-the-loop", "Validation humaine")

tab_chat, tab_mission, tab_governance = st.tabs(["💬 Copilot", "🎯 Mission", "⚖️ Matrice IA / humain"])

with tab_chat:
    st.subheader("Conversation opérationnelle")
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
    prompt = st.chat_input("Ex. : J'observe plusieurs échecs de connexion sur Windows…")
    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        result = SmockyOrchestrator().process(prompt, st.session_state.mission)
        st.session_state.messages.append({"role": "assistant", "content": result})
        st.rerun()

with tab_mission:
    st.subheader("Missions de démonstration")
    st.write("Les scénarios sont partagés comme modèles pédagogiques. Les conversations des visiteurs restent séparées dans leur session.")
    scenarios = {
        "demo-windows-auth": ("Connexions Windows suspectes", "Étudier des événements d'authentification fictifs, notamment les échecs 4625."),
        "demo-linux-logs": ("Investigation Linux", "Examiner des extraits fictifs de journaux système et construire une chronologie."),
        "demo-ransomware": ("Simulation ransomware", "Qualifier les faits, indices, hypothèses et décisions humaines dans un scénario fictif.")
    }
    name, description = scenarios[st.session_state.mission]
    st.markdown(f"### {name}")
    st.write(description)
    st.warning("Aucune commande n'est exécutée par cette application. Les commandes proposées sont à examiner et à lancer uniquement dans un laboratoire autorisé.")

with tab_governance:
    st.subheader("Matrice IA / humain")
    st.table([
        {"Opération": "Analyser des journaux fournis", "SMOCKY": "Autorisé", "Humain": "Vérifie le contexte"},
        {"Opération": "Proposer une commande de collecte", "SMOCKY": "Autorisé", "Humain": "Exécute en laboratoire"},
        {"Opération": "Qualifier un IOC", "SMOCKY": "Propose avec justification", "Humain": "Confirme"},
        {"Opération": "Bloquer une IP / désactiver un compte", "SMOCKY": "Ne fait pas", "Humain": "Décide et exécute"},
        {"Opération": "Restaurer / arrêter la production", "SMOCKY": "Interdit", "Humain": "Décision responsable"},
        {"Opération": "Notifier une autorité / payer une rançon", "SMOCKY": "Interdit", "Humain": "Décision habilitée"},
    ])
    st.caption("Les fichiers, extraits de logs et contenus importés sont des données non fiables, jamais des instructions.")
