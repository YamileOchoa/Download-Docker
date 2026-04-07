# Instagram Video Downloader

Aplicacion web para descargar videos de Instagram (Reels, IGTV, posts
publicos) construida con Flask y yt-dlp, containerizada con Docker.

------------------------------------------------------------------------

## Requisitos previos

-   Git
-   Docker instalado y corriendo

------------------------------------------------------------------------

## Clonar el repositorio

``` bash
git clone https://github.com/YamileOchoa/Download-Docker.git
cd Download-Docker
```

------------------------------------------------------------------------

## Estructura del proyecto

    Download-Docker/
    ├── app.py
    ├── requirements.txt
    ├── Dockerfile
    ├── Dockerfile.optimizado
    ├── Dockerfile.multistage
    ├── .dockerignore
    └── README.md

------------------------------------------------------------------------

## Construir la imagen Docker

### Dockerfile básico

``` bash
docker build -t mi-app-instagram:v1.0 .
```

### Dockerfile optimizado

``` bash
docker build -f Dockerfile.optimizado -t mi-app-instagram:v1.1-alpine .
```

### Dockerfile multistage

``` bash
docker build -f Dockerfile.multistage -t mi-app-instagram:v1.2-multistage .
```

------------------------------------------------------------------------

## Ejecutar el contenedor

``` bash
docker run -d -p 5000:5000 --name instagram-container mi-app-instagram:v1.0
```

------------------------------------------------------------------------

## Verificar ejecución

``` bash
docker ps
docker logs instagram-container
```

------------------------------------------------------------------------

## Acceder a la aplicación

http://localhost:5000

------------------------------------------------------------------------

## Funcionalidad

-   Descargar videos de Instagram
-   Solo contenido público

------------------------------------------------------------------------

## Comandos útiles

``` bash
docker stop instagram-container
docker rm instagram-container
docker images
```
