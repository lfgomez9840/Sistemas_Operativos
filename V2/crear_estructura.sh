#!/bin/bash

VERDE='\033[0;32m'
NC='\033[0m'

echo -e "${VERDE}Iniciando simulación de sistema de archivos...${NC}"

mkdir -p sistema_educativo/usuarios/ana/{documentos,imagenes,proyectos}
mkdir -p sistema_educativo/usuarios/brayan/{documentos,imagenes,proyectos}
mkdir -p sistema_educativo/usuarios/carla/{documentos,imagenes,proyectos}
mkdir -p sistema_educativo/aplicaciones/{navegador,editor_texto,terminal}

touch sistema_educativo/usuarios/ana/documentos/informe.txt
touch sistema_educativo/usuarios/ana/imagenes/foto.png
touch sistema_educativo/usuarios/ana/proyectos/codigo.py

touch sistema_educativo/usuarios/brayan/documentos/tarea.txt
touch sistema_educativo/usuarios/brayan/imagenes/perfil.png
touch sistema_educativo/usuarios/brayan/proyectos/app.py

touch sistema_educativo/usuarios/carla/documentos/notas.txt
touch sistema_educativo/usuarios/carla/imagenes/diseno.png
touch sistema_educativo/usuarios/carla/proyectos/main.py

echo -e "${VERDE}Generando evidencia...${NC}"

if command -v tree >/dev/null 2>&1; then
    tree sistema_educativo > evidencia_tree.txt
else
    find sistema_educativo > evidencia_tree.txt
fi

echo -e "${VERDE}✅ Sistema creado correctamente${NC}"
