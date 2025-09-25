from datetime import datetime

def get_nlp_response(message: str) -> str:
    msg = message.lower()

    if "luminosité" in msg or "capteur" in msg:
        return "le capteur mesure la lumière ambiante en temps réel."
    if "bonjour" in msg:
        return "bonjour, je suis l’assistant du projet iot."
    if "who made this" in msg:
        return "hiba et hajar ont construit ce projet."
    if "heure" in msg:
        return f"il est {datetime.now().strftime('%H:%M')}"

    return "je peux te renseigner sur la luminosité et le capteur."