# 📧 Système d'Envoi d'Emails Marketing

## 📋 Description du Projet

Ce projet automatise l'envoi d'emails de bienvenue à des utilisateurs inscrits en utilisant l'API **Brevo** (anciennement Sendinblue). Le système lit une liste d'utilisateurs à partir d'un fichier CSV et envoie des emails personnalisés avec leurs prénoms.

---

## 🎯 Objectifs

- ✅ Automatiser l'envoi d'emails aux nouveaux inscrits
- ✅ Personnaliser les emails avec le prénom de chaque utilisateur
- ✅ Journaliser tous les envois pour suivre les succès et les erreurs
- ✅ Gérer les erreurs de manière robuste

---

## 📁 Structure des Fichiers

### 1. **send_email.py** 🐍

Le script Python principal qui :

- Récupère les données des inscrits depuis un fichier CSV
- Envoie des emails personnalisés via l'API Brevo
- Enregistre les résultats dans un fichier journal

**Fonctionnalités principales :**

```python
- Configuration de l'API Brevo
- Fonction send_email(to_email, prenom) : Envoie un email personnalisé
- Fonction main() : Lit le fichier CSV et envoie les emails
```

### 2. **inscrits.txt** 📊

Fichier CSV contenant la liste des utilisateurs inscrits avec les colonnes :

- `email` : Adresse email de l'utilisateur
- `prenom` : Prénom de l'utilisateur
- `date_inscription` : Date d'inscription

**Exemple :**

```
email,prenom,date_inscription
othmandone@gmail.com,othman,2025-01-21
```

### 3. **email_log.txt** 📝

Fichier journal automatiquement généré qui enregistre :

- Les emails envoyés avec succès ✔
- Les erreurs d'envoi ❌
- Les horodatages et messages de statut

**Exemple :**

```
2025-12-10 21:48:08,691 - INFO - Email envoyé avec succès à othmandone@gmail.com
```

---

## 🚀 Utilisation

### Prérequis

```bash
pip install requests python-dotenv
```

### Configuration de l'API

1. **Créer un fichier `.env`** à la racine du projet :

```env
# Brevo API Configuration
BREVO_API_KEY=votre_clé_api_brevo_ici

# Sender Email Configuration
SENDER_EMAIL=votre_email@example.com
```

2. Vous pouvez utiliser le fichier `.env.example` comme modèle

3. **N'oubliez pas :** Le fichier `.env` est ignoré par Git (voir `.gitignore`)

### Exécution du script

```bash
python send_email.py
```

### Résultat

- Les emails sont envoyés à tous les contacts du fichier `inscrits.txt`
- Un journal détaillé est généré dans `email_log.txt`
- Les messages d'état s'affichent en temps réel dans la console

---

## 🔐 Configuration

Les paramètres importants sont définis en haut du script :

| Paramètre      | Description                              |
| -------------- | ---------------------------------------- |
| `API_KEY`      | Clé API Brevo pour l'authentification    |
| `API_URL`      | URL de l'API d'envoi d'emails Brevo      |
| `SENDER_EMAIL` | Adresse email de l'expéditeur            |
| `CSV_FILE`     | Chemin du fichier contenant les inscrits |

---

## 📊 Format du Contenu de l'Email

Les emails envoyés ont le format suivant :

**Subject :**

```
Bienvenue {prenom} !
```

**Contenu HTML :**

```html
<h1>Bonjour {prenom}, bienvenue sur notre plateforme !</h1>
```

---

## 🛠️ Gestion des Erreurs

Le script gère les erreurs potentielles :

✅ **Succès** (Status codes 200, 201)

- Email enregistré avec un message INFO

❌ **Erreurs**

- Problèmes de connexion API
- Adresses email invalides
- Erreurs de réseau

Toutes les erreurs sont enregistrées dans `email_log.txt` pour un suivi ultérieur.

---

## 📈 Architecture du Flux

```
┌─────────────────────┐
│  inscrits.txt       │
│  (Liste d'emails)   │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  send_email.py      │
│  (Script Python)    │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  API Brevo          │
│  (Envoi d'emails)   │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  email_log.txt      │
│  (Journal d'envoi)  │
└─────────────────────┘
```

---

## 📱 Exemple d'Exécution

**Sortie console :**

```
Réponse API pour othmandone@gmail.com :
Status code : 201
Contenu API : {"id":1,"email":"othmandone@gmail.com"}

✔ Email envoyé à othmandone@gmail.com
```

**Journal généré :**

```
2025-12-10 21:48:08,691 - INFO - Email envoyé avec succès à othmandone@gmail.com
```

---

## 📧 Capture d'Écran de l'Email Reçu

L'email de bienvenue envoyé à othman par le système :

![Email Screenshot - Bienvenue othman](email_receiving.jpeg)

**Détails de l'email reçu :**

- **De :** wiamebouhssar@10340817.brevosend.com (Service Brevo)
- **À :** othmandone@gmail.com
- **Sujet :** Bienvenue othman !
- **Contenu :** "Bonjour othman, bienvenue sur notre plateforme !"
- **Heure d'envoi :** 9:48 PM
- **Statut :** ✔ Email reçu avec succès

---

## ⚠️ Points Importants

1. **Sécurité** : Ne partagez pas votre `API_KEY` publiquement
2. **Quotas** : Vérifiez les limites de votre plan Brevo
3. **Format CSV** : Assurez-vous que le fichier utilise `;` ou `,` comme séparateur
4. **Encodage** : Utilisez UTF-8 pour les fichiers contenant des caractères spéciaux

---
