# SMOCKY — Cybersecurity Operational Copilot

Prototype web public minimal, conçu pour une démonstration Cyber Immersion.

## Principes
- Mode déterministe hors ligne, sans clé API.
- L'IA propose ; l'humain vérifie et décide.
- Aucune commande système n'est exécutée.
- Les scénarios fournis sont fictifs.
- Ne pas déposer de données sensibles dans la démo publique.

## Lancer en local

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## Déployer gratuitement
1. Créer un dépôt GitHub public et y pousser ces fichiers.
2. Ouvrir https://share.streamlit.io/
3. Se connecter avec GitHub.
4. Choisir le dépôt, la branche `main` et le fichier `app.py`.
5. Déployer.

GitHub héberge le code ; Streamlit Community Cloud exécute l'application Python.

## Limites de ce starter
- Pas d'authentification.
- Pas de base de données multi-utilisateur.
- Les conversations reposent sur la session Streamlit.
- Les scénarios sont des modèles communs, pas des espaces collaboratifs synchronisés.
- Pas d'import de fichiers ni d'exécution de commandes.
- L'hébergement gratuit peut redémarrer et ne garantit pas une persistance locale.

Avant d'ajouter une collaboration réelle, mettre en place authentification, autorisations, isolation des données, stockage persistant et journalisation adaptée.
