#!/usr/bin/python3
# -*- coding: utf-8 -*-
#Modules externes
import os
import logging
import csv
import xml.etree.ElementTree as ET
import mail
#Modules maison 
from logs import logs

SERVICE = "Mailing_Orcid"

LOGS_LEVEL = 'DEBUG'
LOGS_DIR = os.getenv('LOGS_PATH')

file_name = 'test.csv'
subject = "L'université de Bordeaux souhaiterait ajouter une affiliation validée à votre dossier ORCID"
mailfrom = "doc-soutienrecherche@u-bordeaux.fr"

#On initialise le logger
logs.init_logs(LOGS_DIR,SERVICE,LOGS_LEVEL)
log_module = logging.getLogger(SERVICE)
log_module.info("Début du traitement")

def file_in_array(file) :
    """ Récupère le fichier csv et retourne une liste 

    Args:
        file (_string_): chemin d'accès au fichier

    Returns:
        booléen : statut de l'opération True = réussie, False = Echec
        array : liste des lignes du fichier en array
    """
    try : 
            with open(file_name, 'r', encoding='utf-8', newline='') as f:
                reader = csv.reader(f, delimiter=',')
                headers = next(reader)
                return True, list(reader)
    except Exception as e:
        log_module.error("{}::Impossible de traiter le fichier::{}".format(file_name,str(e)))
        return False, []

# write the HTML part


# On récupère le fichier
statut, rows_list = file_in_array(file_name)
if not statut :
    log_module.error("ARRET DU TRAITEMENT")
    exit(1)
log_module.info("Fichier traité")
log_module.info("Début de l'analyse des données")
for row in rows_list:
    mail_to = row[0]
    orcid_link = row[1]
    log_module.debug("{}".format(mail_to))
    message = mail.Mail()
    msg = """\
        <html>
        <body>
            <p>Bonjour,</p>

            <p>Vous avez créé votre profil chercheur sur ORCID, nous vous contactons au sujet des informations présentes sur votre profil. Le Service transversal de soutien à la recherche (Direction de la documentation) de l’Université de Bordeaux, souhaite mettre à jour l’affiliation à votre laboratoire et à votre établissement dans votre profil ORCID dans la rubrique Emploi (Employment). Cette opération permettra d’augmenter la visibilité de vos résultats et d’obtenir la reconnaissance que vous méritez en certifiant votre compte, de faciliter le partage d’informations précises et faisant autorité via l’affiliation institutionnelle, et de réduire pour vous la charge administrative.</p>

            <p>A cette fin, nous avons besoin de recueillir votre autorisation ; il vous suffit de cliquer sur <a href="{}">ce lien</a> et de vous connecter à votre compte ORCID.</p>
            
            <p>Si vous n’avez pas encore de compte ORCID, vous pouvez vous en créer en cliquant <a href="{}">ce lien</a>.</p>

            <p>Pour toute aide ou tout renseignement complémentaire, n’hésitez pas à nous contacter à l’adresse <a href="mailto:doc-soutienrecherche@u-bordeaux.fr">doc-soutienrecherche@u-bordeaux.fr</a> ou par retour de ce message.</p>

            <p>Nous vous remercions par avance de votre collaboration, bien cordialement,</p>
            <p>L’équipe Soutien à la recherche, Direction de la documentation</p>

        </body>
        </html>
        """.format(orcid_link,orcid_link)

    # write the text/plain part
    message.envoie(mailfrom=mailfrom,mailto=mail_to,subject=subject,text=msg)

