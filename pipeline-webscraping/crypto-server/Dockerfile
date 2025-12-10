# Utilise l'image officielle Nginx
FROM nginx:alpine

# Supprime la configuration par défaut
RUN rm /usr/share/nginx/html/*

# Copie le fichier HTML dans le dossier par défaut de Nginx
COPY cryptos.html /usr/share/nginx/html/cryptos.html

# Expose le port 80
EXPOSE 80

# Commande par défaut (déjà définie dans l'image Nginx)
CMD ["nginx", "-g", "daemon off;"]

