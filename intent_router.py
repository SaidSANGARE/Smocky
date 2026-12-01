def classify_intent(message: str) -> str:
    text = message.lower()
    if any(x in text for x in ["4625", "connexion", "authentification", "mot de passe", "login"]):
        return "authentication"
    if any(x in text for x in ["ransomware", "rançon", "chiffr", "vcenter", "datastore"]):
        return "ransomware"
    if any(x in text for x in ["commande", "powershell", "linux", "kali", "terminal"]):
        return "commands"
    if any(x in text for x in ["ioc", "ip ", "hash", "domaine", "indicateur"]):
        return "ioc"
    return "general"
