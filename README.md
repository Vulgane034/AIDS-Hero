# MediBot Expert: Chatbot Médical Intelligent

## 📝 Description

**MediBot Expert** est un assistant chatbot spécialisé dans le domaine médical, conçu pour fournir des conseils de premiers soins. Son objectif est d'aider les utilisateurs à gérer des situations médicales courantes avant une consultation professionnelle, sans jamais remplacer l'avis d'un médecin.

L'application intègre un système de recommandation intelligent et un tableau de bord pour analyser les interactions des utilisateurs, tout en garantissant l'anonymisation des données.

## ✨ Fonctionnalités

- **Chatbot Interactif** : Une interface de conversation fluide pour poser des questions sur des symptômes et obtenir des conseils de premiers soins.
- **Système de Recommandation** : Utilise les algorithmes TF-IDF et la similarité cosinus pour suggérer des réponses qui ont déjà été validées comme utiles par d'autres utilisateurs, améliorant ainsi la pertinence et la rapidité des conseils.
- **Validation des Réponses** : Permet aux utilisateurs de marquer une réponse comme "validée", enrichissant ainsi la base de connaissances pour les futures recommandations.
- **Tableau de Bord de Statistiques** : Une page dédiée (`Dashboard`) qui affiche les statistiques sur les questions (prompts) les plus fréquemment posées, offrant un aperçu des préoccupations les plus courantes des utilisateurs. Les données sont agrégées et anonymisées.
- **Sécurité et Modularité** : La clé d'API est stockée dans un fichier de configuration séparé et ignoré par Git (`.gitignore`) pour garantir la sécurité.

## 📂 Structure du Projet

```
.
├── 1_🤖_Chatbot.py              # Fichier principal de l'application Streamlit (page du chatbot)
├── pages/
│   └── 2_📊_Dashboard.py         # Page du tableau de bord de statistiques
├── recommendations.py            # Logique du système de recommandation (TF-IDF)
├── config.py                     # Fichier de configuration pour la clé d'API (doit être créé)
├── validated_responses.json      # Fichier JSON pour stocker les réponses validées
├── requirements.txt              # Dépendances du projet
└── README.md                     # Ce fichier
```

## 🚀 Comment Lancer le Projet

Suivez ces étapes pour configurer et lancer l'application en local.

### 1. Prérequis

- Python 3.8 ou supérieur
- `pip` (gestionnaire de paquets Python)

### 2. Installation

Clonez le dépôt et installez les dépendances nécessaires :

```bash
git clone <URL_DU_DEPOT>
cd <NOM_DU_REPERTOIRE>
pip install -r requirements.txt
```

### 3. Configuration de la Clé d'API

1.  Créez un fichier nommé `config.py` à la racine du projet.
2.  Ajoutez votre clé d'API Google Generative AI dans ce fichier :

```python
# config.py
API_KEY = "VOTRE_CLE_D_API_ICI"
```

### 4. Lancement de l'Application

Une fois l'installation et la configuration terminées, lancez l'application Streamlit avec la commande suivante :

```bash
streamlit run 1_🤖_Chatbot.py
```

Ouvrez votre navigateur et accédez à l'URL locale affichée dans le terminal (généralement `http://localhost:8501`).

## ⚠️ Avertissement

Ce chatbot est un outil d'information et ne remplace en aucun cas un diagnostic ou une consultation médicale professionnelle. Consultez toujours un médecin pour tout problème de santé.
