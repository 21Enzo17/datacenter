# Datacenter de Enzo Meneghini

Portfolio en 3D: un recorrido por un datacenter (Three.js r170 + GSAP), en español e inglés. El contenido sale de `../resumes/general/general.json`, que se genera desde el CV Maestro.

## Archivos
- `template.html`: la página (estilos, interfaz y escena 3D).
- `build.py`: inyecta el contenido, la foto (`me.webp`) y la captura de isitmyisp (`isp-tv.jpg`). Genera `datacenter.html` (para el artifact) y `deploy/index.html` (para el sitio).
- Para regenerar: `python3 build.py`

## Publicar en datacenter.enzo-meneghini.com
El sitio corre en el servidor propio (IP 54.232.119.62, el mismo que www.enzo-meneghini.com).

1. DNS: crear un registro A `datacenter` → `54.232.119.62` en el proveedor del dominio.
2. Servidor: copiar la página.
   ```
   ssh usuario@54.232.119.62 'sudo mkdir -p /var/www/datacenter'
   scp deploy/index.html usuario@54.232.119.62:/tmp/index.html
   ssh usuario@54.232.119.62 'sudo mv /tmp/index.html /var/www/datacenter/index.html'
   ```
3. nginx: `/etc/nginx/sites-available/datacenter`
   ```
   server {
     listen 80;
     server_name datacenter.enzo-meneghini.com;
     root /var/www/datacenter;
     index index.html;
     location / { try_files $uri /index.html; }
     gzip on; gzip_types text/html;
   }
   ```
   `sudo ln -s /etc/nginx/sites-available/datacenter /etc/nginx/sites-enabled/ && sudo nginx -t && sudo systemctl reload nginx`
4. HTTPS: `sudo certbot --nginx -d datacenter.enzo-meneghini.com`

La página carga Three.js y GSAP desde jsDelivr y cdnjs, y las fuentes desde Google Fonts: no hace falta instalar nada en el servidor.
