# Mailing ORCID

Petit script de publipostage réalisé à la demande du STSR, permettant d'envoyer aux chercheurs des demandes de consentement pour le rattachement de leur profil orcid à l'Université de Bordeaux. Voir la documention sur l'[Affiliation Manager](https://info.orcid.org/affiliation-manager/).

Le programme attens un entrée un ficher CSV avec :
 - Dans la première colonne, le mail du chercheur
 - Dans la seconde colonne, le lien vers la page d'autorisation fourni par l'affiliation Manager

Télécharger ou cloner l'ensemble du répertoire. Puis faites 
```
pip install -r requirements.txt
```
Dans **main.py** modifier la variable **file_name** pour la faire ponter vers le fichier CSV contenant les adresses emails.

Dans **mail.py** et **mail_start_tls** renseigner les variables :
- __maillogin__ 
- __mailpwd__
- __smtpserver__
- __smtpport__

