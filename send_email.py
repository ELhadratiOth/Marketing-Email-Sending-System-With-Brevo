import requests
import csv
import logging
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# CONFIGURATION

API_KEY = os.getenv('BREVO_API_KEY')
API_URL = 'https://api.brevo.com/v3/smtp/email'

SENDER_EMAIL = os.getenv('SENDER_EMAIL', 'wiamebouhssar@gmail.com')
CSV_FILE = 'inscrits.txt' 

# LOGGING

logging.basicConfig(
    filename='email_log.txt',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


# ENVOI D'EMAIL

def send_email(to_email, prenom):
    payload = {
        'sender': {'email': SENDER_EMAIL},
        'to': [{'email': to_email}],  # <-- CORRECTION ICI
        'subject': f"Bienvenue {prenom} !",
        'htmlContent': f"<h1>Bonjour {prenom}, bienvenue sur notre plateforme !</h1>"
    }

    headers = {
        'api-key': API_KEY,
        'Content-Type': 'application/json'
    }

    try:
        response = requests.post(API_URL, headers=headers, json=payload)

        print(f"Réponse API pour {to_email} :")
        print(f"Status code : {response.status_code}")
        print(f"Contenu API : {response.text}\n")

        if response.status_code in [200, 201]:
            logging.info(f"Email envoyé avec succès à {to_email}")
            print(f"✔ Email envoyé à {to_email}\n")
        else:
            logging.error(f"Échec de l'envoi à {to_email} : {response.text}")
            print(f"❌ Problème d'envoi à {to_email}\n")

    except Exception as e:
        logging.error(f"Erreur lors de l'envoi à {to_email} : {e}")
        print(f"❌ Erreur lors de l'envoi à {to_email}\n")


# LECTURE CSV

def main():
    with open(CSV_FILE, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            email = row['email'].strip()
            prenom = row['prenom'].strip()
            send_email(email, prenom)

if __name__ == "__main__":
    main()
