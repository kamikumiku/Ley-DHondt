# Proyecto de cálculo de votos — Método D’Hondt

## 📌 Descripción

Este proyecto consiste en el desarrollo de un programa en Python que simula el reparto de escaños de unas elecciones mediante el método D’Hondt. Su objetivo es distribuir **4 escaños entre 3 partidos políticos (A, B y C)** en función del número de votos obtenidos por cada uno.

Para realizar el reparto, se aplican las siguientes reglas:

- Solo pueden participar los partidos que hayan obtenido más del **3 % del total de votos de los partidos**.
- Los votos en blanco se registran y se muestran en el resultado, pero no se incluyen en el cálculo del porcentaje ni en el reparto de escaños.
- Los votos de cada partido que supere el umbral electoral se dividen entre 1, 2, 3 y 4.
- Los cuatro cocientes más altos determinan qué partidos reciben los escaños.

El proyecto también permite practicar el control de versiones mediante Git y la gestión de repositorios en GitHub, incluyendo la creación de ramas, la realización de commits y la integración de cambios.

**Repositorio oficial del proyecto:**  
https://github.com/kamikumiku/Ley-DHondt

## 🚀 Requisitos

Para trabajar con el proyecto es necesario disponer de:

- **Python 3.x:** para ejecutar el programa.
- **Git:** para gestionar las versiones del código desde una terminal.
- **Una cuenta de GitHub:** para gestionar el repositorio remoto.
- **Un editor de código:** como Visual Studio Code, aunque se puede utilizar cualquier otro.

Para comprobar que Python y Git están instalados correctamente, se pueden ejecutar los siguientes comandos:

```bash
python3 --version
git --version
```

En Windows, si el comando `python3` no está disponible, se puede utilizar `python` o `py`.

No es necesario instalar librerías adicionales de Python.

## 📦 Instalación

### Opción 1: Clonar el repositorio mediante Git

1. Clonar el repositorio desde GitHub:

```bash
git clone https://github.com/kamikumiku/Ley-DHondt.git
```

2. Acceder al directorio del proyecto:

```bash
cd Ley-DHondt
```

### Opción 2: Descargar el proyecto desde GitHub

1. Acceder al repositorio:

   https://github.com/kamikumiku/Ley-DHondt

2. Pulsar el botón verde **Code**.
3. Seleccionar **Download ZIP**.
4. Descomprimir el archivo descargado.
5. Abrir la carpeta del proyecto.

### Estructura del proyecto

```text
Ley-DHondt/
├── votos.py
└── README.md
```

- `votos.py`: contiene el código del programa y la lógica del reparto de escaños.
- `README.md`: contiene la documentación sobre el funcionamiento, la ejecución y el control de versiones del proyecto.

## 🧪 Ejecución

Para ejecutar el programa, abrir una terminal dentro del directorio del proyecto y utilizar el siguiente comando:

```bash
python3 votos.py
```

En Windows también se puede ejecutar mediante:

```bash
python votos.py
```

El funcionamiento del programa se divide en las siguientes fases:

1. Solicitar el número de votos de cada partido.
2. Solicitar el número de votos en blanco.
3. Calcular el total de votos de los partidos.
4. Calcular el porcentaje de votos obtenido por cada partido.
5. Identificar los partidos que superan el umbral electoral del 3 %.
6. Calcular los cocientes mediante el método D’Hondt.
7. Asignar los escaños a los partidos correspondientes.
8. Mostrar los resultados finales.

## 📌 Ejemplo de uso

Supongamos que los resultados de una votación son los siguientes:

| Candidatura | Número de votos | Porcentaje |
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

Se seleccionan los cuatro cocientes más altos:

- 1.000 — Partido A.
- 500 — Partido A.
- 400 — Partido B.
- 333,33 — Partido A.

### Salida esperada

```text
Partido A: 3 escaños
Partido B: 1 escaño
Partido C: 0 escaños
Votos en blanco: 100
```

El resultado dependerá de los votos introducidos en cada ejecución.

## 🧱 Flujo de trabajo Git

Git permite registrar los cambios realizados en el código, mantener un historial de versiones y desarrollar nuevas funcionalidades sin modificar directamente la rama principal.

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

Crear una rama independiente para trabajar en las mejoras del programa:

```bash
git checkout -b feature-nuevo-calculo
```

Esta rama permite realizar modificaciones sin afectar directamente a la rama principal `main`.

### 5. Realizar modificaciones

Editar el archivo `votos.py`, guardar los cambios y ejecutar el programa para comprobar su funcionamiento.

Para consultar el estado del repositorio y las modificaciones realizadas:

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

Si aparecen conflictos, se deben resolver antes de completar la fusión.

### 8. Subir los cambios a GitHub

Si el repositorio se ha creado desde cero en local, vincularlo con el repositorio remoto mediante:

```bash
git remote add origin https://github.com/kamikumiku/Ley-DHondt.git
```

Si el repositorio se ha clonado, normalmente ya dispone del remoto `origin`.

Para subir la rama principal:

```bash
git push -u origin main
```

Para subir la rama secundaria:

```bash
git push -u origin feature-nuevo-calculo
```

Para actualizar posteriormente la rama principal:

```bash
git push origin main
```

### 9. Consultar el historial de cambios

Para visualizar los commits, las ramas y las fusiones realizadas:

```bash
git log --oneline --graph --all
```

## 🌐 Gestión del proyecto desde GitHub

El control de versiones también se puede realizar directamente desde la interfaz web de GitHub, sin necesidad de utilizar comandos en la terminal.

El procedimiento consiste en:

1. Crear el repositorio `Ley-DHondt`.
2. Subir los archivos `README.md` y `votos.py`.
3. Realizar el commit inicial en la rama `main`.
4. Crear la rama `feature-nuevo-calculo`.
5. Modificar el código del programa desde la rama secundaria.
6. Guardar las modificaciones mediante un nuevo commit.
7. Crear una Pull Request.
8. Fusionar la rama secundaria con la rama principal.
9. Comprobar el historial de cambios.

### Enlaces del proyecto

- [Repositorio principal](https://github.com/kamikumiku/Ley-DHondt)
- [Código fuente — votos.py](https://github.com/kamikumiku/Ley-DHondt/blob/main/votos.py)
- [Documentación — README.md](https://github.com/kamikumiku/Ley-DHondt/blob/main/README.md)
- [Historial de commits](https://github.com/kamikumiku/Ley-DHondt/commits/main/)
- [Ramas del proyecto](https://github.com/kamikumiku/Ley-DHondt/branches)
- [Pull Requests](https://github.com/kamikumiku/Ley-DHondt/pulls)

## 📌 Notas

- El programa está diseñado para repartir un máximo de cuatro escaños entre tres partidos políticos.
- Un partido que obtenga exactamente el 3 % queda excluido, ya que el enunciado exige superar dicho porcentaje.
- Los votos en blanco se registran, pero no intervienen en el reparto de escaños.
- Se recomienda probar el programa con diferentes cantidades de votos, incluyendo empates, ausencia de votos y partidos por debajo del umbral electoral.
- Se recomienda utilizar mensajes de commit claros y descriptivos.
- Este proyecto tiene una finalidad educativa y aplica una versión simplificada del método D’Hondt.

---

## 👩‍💻 Autora

**Katia Fatima Yagoub Aoun**

- Ciclo Formativo de Grado Superior en Administración de Sistemas Informáticos en Red (ASIR).
- IES Villaverde.
- GitHub: [@kamikumiku](https://github.com/kamikumiku)

**Curso académico 2026/2027**
