def build_response(intent: str, message: str, mission_id: str) -> str:
    if intent == "authentication":
        return (
            "**Piste : investigation des authentifications.**\n\n"
            "Un échec de connexion ne prouve pas à lui seul une compromission. "
            "Dans un laboratoire Windows autorisé, tu peux collecter les événements 4625 :\n\n"
            "```powershell\n"
            "Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4625} -MaxEvents 30 |\n"
            "  Select-Object TimeCreated, Id, Message\n"
            "```\n\n"
            "**Pourquoi :** l'événement 4625 correspond à un échec d'ouverture de session.\n\n"
            "**À vérifier dans le résultat :** compte ciblé, heure, type de connexion, "
            "adresse source si disponible et répétition des échecs.\n\n"
            "Colle un extrait fictif ou anonymisé du résultat. Je pourrai ensuite t'aider "
            "à distinguer les faits des hypothèses. Cette commande lit le journal ; "
            "elle ne bloque aucune connexion."
        )
    if intent == "ransomware":
        return (
            "**Piste : qualification d'un incident ransomware.**\n\n"
            "Commence par séparer les faits confirmés, les indices et les hypothèses. "
            "Ne redémarre pas, ne restaure pas et ne supprime aucun élément sur la seule "
            "base d'une suspicion.\n\n"
            "1. Note l'heure et la source de chaque observation.\n"
            "2. Préserve les preuves et leurs empreintes.\n"
            "3. Identifie les systèmes potentiellement concernés.\n"
            "4. Escalade toute décision de confinement ou de restauration au responsable humain.\n\n"
            "Décris les observations réellement disponibles ; je ne supposerai pas que le "
            "chiffrement ou la propagation sont confirmés."
        )
    if intent == "commands":
        return (
            "**Je peux te guider sur les commandes, sans les exécuter.**\n\n"
            "Précise le système (Windows, Linux ou Kali), l'objectif et si tu travailles "
            "dans un laboratoire autorisé. Je proposerai une commande de collecte adaptée, "
            "son explication, ses prérequis et ses effets secondaires."
        )
    if intent == "ioc":
        return (
            "**Piste : qualification d'indicateurs.**\n\n"
            "Transmets l'indicateur exact et sa provenance (journal, alerte, fichier, capture). "
            "Je distinguerai sa valeur observée, son contexte et son niveau de qualification. "
            "Aucune réputation externe ne sera inventée."
        )
    return (
        "Je peux t'accompagner comme copilote SOC / Blue Team / DFIR.\n\n"
        "Pour commencer, indique :\n"
        "1. Le contexte de la mission.\n"
        "2. Ton environnement technique.\n"
        "3. Ce que tu as observé concrètement.\n"
        "4. Ce que tu as déjà essayé.\n\n"
        "Je proposerai ensuite une prochaine étape vérifiable. "
        "Je ne prétendrai jamais avoir exécuté une commande."
    )
