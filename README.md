# Proyecto de cálculo de votos — Método D’Hondt

## Descripción

Este proyecto consiste en el desarrollo de un programa en Python que simula el reparto de escaños de unas elecciones mediante el método D’Hondt. Su objetivo es distribuir **4 escaños entre 3 partidos políticos (A, B y C)** en función del número de votos obtenidos por cada uno.

Para realizar el reparto, se aplican las siguientes reglas:

- Solo pueden participar los partidos que hayan obtenido más del **3 % del total de votos de los partidos**.
- Los votos en blanco se registran y se muestran en el resultado, pero no se incluyen en el cálculo del porcentaje ni en el reparto de escaños, según las reglas simplificadas de esta práctica.
- Los votos de cada partido que supere el umbral electoral se dividen entre 1, 2, 3 y 4.
- Los cuatro cocientes más altos determinan qué partidos reciben los escaños.

El proyecto también permite practicar el control de versiones mediante Git y la gestión de repositorios en GitHub, incluyendo la creación de ramas, la realización de commits y la integración de cambios.

## Requisitos

Para trabajar con el proyecto es necesario disponer de:

- **Python 3.x:** para ejecutar el programa.
- **Git:** para gestionar las versiones del código.
- **Una cuenta de GitHub:** para alojar el repositorio remoto, si se desea publicar el proyecto.
- **Un editor de código:** como Visual Studio Code, aunque se puede utilizar cualquier otro.

Para comprobar que Python y Git están instalados correctamente, se pueden ejecutar los siguientes comandos en la terminal:

```bash
python3 --version
git --version
```

En Windows, si el comando `python3` no está disponible, se puede utilizar `python` o `py`.

## Instalación

1. Clonar el repositorio desde GitHub:

   ```bash
   git clone https://github.com/kamikumiku/tu-proyecto.git
   ```

2. Acceder al directorio del proyecto:

   ```bash
   cd tu-proyecto
   ```

3. Comprobar que el directorio contiene los archivos principales:

   ```text
   tu-proyecto/
   ├── votos.py
   └── README.md
   ```

   - `votos.py`: archivo que contiene el código del programa y la lógica del reparto de escaños.
   - `README.md`: documentación sobre el funcionamiento, la ejecución y el control de versiones del proyecto.

Se debe sustituir `tu-usuario` y `tu-proyecto` por el nombre de usuario de GitHub y el nombre real del repositorio.

## Ejecución

Para ejecutar el programa, abrir una terminal dentro del directorio del proyecto y utilizar el siguiente comando:

```bash
python3 votos.py
```

En Windows también se puede ejecutar mediante:

```bash
python votos.py
```

El funcionamiento previsto del programa se divide en las siguientes fases:

1. Obtener el número de votos de cada partido y los votos en blanco.
2. Calcular el total de votos de los partidos.
3. Calcular el porcentaje de votos obtenido por cada partido.
4. Identificar los partidos que superan el umbral electoral del 3 %.
5. Calcular los cocientes mediante el método D’Hondt.
6. Asignar los cuatro escaños a los partidos correspondientes.
7. Mostrar los resultados finales, incluyendo los votos en blanco.

## Ejemplo de uso

Supongamos que los resultados de una votación son los siguientes:

| Candidatura | Número de votos | Porcentaje sobre los votos de los partidos |
| --- | ---: | ---: |
| Partido A | 1.000 | 64,52 % |
| Partido B | 400 | 25,81 % |
| Partido C | 150 | 9,68 % |
| Votos en blanco | 100 | No se incluye |

El total de votos de los partidos es de 1.550. Los tres partidos superan el umbral del 3 %, por lo que todos participan en el reparto.

### Cálculo mediante el método D’Hondt

| Partido | División entre 1 | División entre 2 | División entre 3 | División entre 4 |
| --- | ---: | ---: | ---: | ---: |
| A | **1.000** | **500** | **333,33** | 250 |
| B | **400** | 200 | 133,33 | 100 |
| C | 150 | 75 | 50 | 37,50 |

Se seleccionan los cuatro cocientes más altos: 1.000, 500, 400 y 333,33. Tres corresponden al partido A y uno al partido B.

### Salida esperada

```text
Partido A: 3 escaños
Partido B: 1 escaño
Partido C: 0 escaños
Votos en blanco: 100
```

Este ejemplo es ilustrativo; el resultado dependerá de los votos utilizados en cada ejecución. Los porcentajes y cocientes de las tablas se muestran redondeados únicamente para facilitar su lectura.

## Flujo de trabajo Git

Git permite registrar los cambios realizados en el código, mantener un historial de versiones y trabajar en nuevas funcionalidades sin modificar directamente la rama principal.

### 1. Inicializar el repositorio

Si el proyecto se crea desde cero en local, ejecutar:

```bash
git init -b main
```

Si se ha clonado un repositorio existente, este paso no es necesario.

### 2. Añadir los archivos

Incorporar los archivos del proyecto al área de preparación de Git:

```bash
git add .
```

### 3. Crear el commit inicial

Guardar la primera versión del proyecto con un mensaje descriptivo:

```bash
git commit -m "Inicialización del proyecto"
```

### 4. Crear una nueva rama

Crear una rama independiente para trabajar en las mejoras del cálculo de escaños:

```bash
git checkout -b feature-nuevo-calculo
```

### 5. Realizar modificaciones

Editar el archivo `votos.py`, guardar los cambios y ejecutar el programa para comprobar su funcionamiento. Se puede consultar el estado del repositorio mediante:

```bash
git status
git diff
```

### 6. Guardar las modificaciones

Añadir y registrar los cambios realizados en la nueva rama:

```bash
git add .
git commit -m "Mejora en el cálculo de escaños"
```

### 7. Fusionar la rama con main

Volver a la rama principal e integrar los cambios desarrollados:

```bash
git checkout main
git merge feature-nuevo-calculo
```

Si aparecen conflictos, se deben resolver en los archivos afectados, añadir los cambios corregidos con `git add .` y completar la fusión con `git commit`.

### 8. Subir los cambios a GitHub

Si el repositorio se ha creado desde cero en local, crear primero un repositorio remoto vacío en GitHub y vincularlo mediante:

```bash
git remote add origin https://github.com/kamikumiku/tu-proyecto.git
```

Si el repositorio se ha clonado, normalmente ya dispone del remoto `origin`. Para subir la rama principal:

```bash
git push -u origin main
```

En posteriores actualizaciones, será suficiente con ejecutar:

```bash
git push origin main
```

Para consultar el historial de commits y ramas:

```bash
git log --oneline --graph --all
```

## Notas

- El reparto debe asignar un máximo de cuatro escaños y respetar el umbral electoral establecido para la práctica.
- Un partido que obtenga exactamente el 3 % queda excluido, ya que el enunciado exige superar dicho porcentaje.
- Se recomienda probar el programa con distintas cantidades de votos, incluyendo partidos por debajo del umbral, votos en blanco, ausencia de votos y empates.
- El criterio de desempate y el tratamiento de una votación sin partidos que superen el umbral deben definirse conforme a las indicaciones del ejercicio, puesto que no se especifican en la descripción original.
- Este proyecto es una simulación educativa y no reproduce necesariamente todas las disposiciones de la legislación electoral española.
- Se recomienda utilizar mensajes de commit claros y descriptivos para facilitar el seguimiento de las modificaciones.
