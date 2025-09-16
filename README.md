# Sistema de Gestión de Tareas con Listas Simples

## Información del Curso
- **Docente:** Jhonatan Andres Mideros Narvaez
- **Semestre:** Cuarto
- **Materia:** Estructuras de Datos
- **Tema:** Listas Simples (Listas Enlazadas Simples)
- **Fecha:** Septiembre 16, 2025

## Descripción del Proyecto

Este proyecto implementa un sistema de gestión de tareas pendientes utilizando únicamente listas enlazadas simples, siguiendo los conceptos fundamentales de estructuras de datos secuenciales vistos en clase.

## Objetivos Académicos

### Objetivo Principal
Aplicar los conceptos de listas simples en un caso de estudio práctico, implementando desde cero una estructura de datos lineal donde cada elemento (nodo) contiene datos y una referencia al siguiente elemento.

### Objetivos Específicos
- Comprender la diferencia entre listas simples y estructuras de datos nativas (arrays)
- Implementar operaciones básicas de listas enlazadas
- Manejar punteros y referencias entre nodos
- Gestionar memoria de forma dinámica
- Aplicar conceptos de estructuras secuenciales

## Fundamentos Teóricos

### ¿Qué son las Listas Simples?
Según el material de clase, una lista simple es una colección de elementos donde cada elemento tiene un sucesor, excepto el último que no tiene sucesor. Cada elemento apunta al siguiente, formando una cadena lineal.

### Características de las Listas Simples
- **Navegación unidireccional:** Solo se puede avanzar hacia adelante
- **Estructura dinámica:** El tamaño puede cambiar durante la ejecución
- **Acceso secuencial:** Para llegar a un elemento específico, se debe recorrer desde el inicio
- **Eficiencia en inserción:** Especialmente eficiente al insertar al inicio de la lista

### Diferencias con Otras Estructuras
- **vs Arrays:** Los elementos no están en posiciones consecutivas de memoria
- **vs Listas Dobles:** Solo tienen un puntero (al siguiente), no al anterior
- **vs Listas Circulares:** El último nodo apunta a null, no al primero

## Arquitectura del Sistema

### Estructura de Datos

#### Clase Nodo
Representa cada tarea individual en la lista:
```python
class Nodo:
    - descripcion: str          # Texto de la tarea
    - completada: bool         # Estado (True/False)
    - prioridad: int          # Nivel de importancia (1-3)
    - siguiente: Nodo         # Puntero al siguiente nodo
```

#### Clase ListaTareas
Gestiona la lista enlazada de tareas:
```python
class ListaTareas:
    - cabeza: Nodo            # Primer nodo de la lista
    - contador: int           # Número total de tareas
```

### Operaciones Implementadas

#### Operaciones Básicas (Requeridas)
1. **Agregar elementos:** Inserción de nuevas tareas al final de la lista
2. **Mostrar la lista:** Recorrido secuencial mostrando todos los elementos
3. **Buscar elementos:** Localización de tareas por descripción

#### Operaciones de Estado
4. **Cambiar estado:** Alternancia entre pendiente/completada
5. **Filtrar por estado:** Mostrar solo pendientes o completadas

#### Operaciones Avanzadas (Agregadas Personalmente)
6. **Eliminar tarea:** Eliminación de nodos específicos de la lista
7. **Limpiar completadas:** Eliminación masiva de tareas terminadas
8. **Estadísticas:** Análisis cuantitativo de la lista

### Justificación de Operaciones Adicionales

La funcionalidad de **eliminación** se agregó como extensión personal del proyecto base por las siguientes razones:

1. **Completitud académica:** Permite demostrar el manejo completo de operaciones CRUD en listas enlazadas
2. **Aplicabilidad práctica:** En un gestor real de tareas, eliminar elementos es fundamental
3. **Complejidad algorítmica:** La eliminación en listas simples presenta desafíos interesantes:
   - Eliminación del primer nodo (caso especial)
   - Eliminación de nodos intermedios (requiere nodo anterior)
   - Gestión de referencias y prevención de memory leaks

## Casos de Uso Implementados

### Escenario de Prueba Principal
1. Agregar múltiples tareas con diferentes prioridades
2. Marcar algunas como completadas
3. Buscar tareas específicas
4. Filtrar por estado (pendientes/completadas)
5. Eliminar tareas individuales
6. Limpiar todas las completadas
7. Generar estadísticas del sistema

### Validaciones del Sistema
- Prevención de descripción vacía
- Validación de opciones de menú
- Confirmación para operaciones destructivas
- Manejo de lista vacía
- Búsqueda case-insensitive

## Restricciones Técnicas

### Limitaciones Implementadas
- **Solo listas enlazadas simples:** Prohibido uso de listas nativas de Python `[]`
- **Sin estructuras auxiliares:** No se utilizan diccionarios, sets u otras estructuras
- **Implementación desde cero:** Todos los algoritmos implementados manualmente
- **Navegación unidireccional:** Respeta la naturaleza de las listas simples

### Principios de Diseño
- **Encapsulación:** Cada clase maneja sus propias responsabilidades
- **Simplicidad:** Interfaz clara e intuitiva
- **Robustez:** Manejo de errores y casos límite
- **Escalabilidad:** Estructura preparada para futuras extensiones

## Relación con el Material de Clase

### Conexión con Ejemplos Académicos

El proyecto sigue la misma filosofía de los ejemplos vistos en clase:

#### Similitud con ContactList
- Estructura de nodo con datos y puntero siguiente
- Operaciones de inserción y recorrido
- Gestión de primer y último nodo

#### Similitud con HistoryNavigation
- Navegación secuencial a través de la lista
- Gestión de nodos head y current
- Operaciones de adición y visualización

#### Evolución del Concepto
El sistema de tareas extiende estos conceptos básicos agregando:
- Estados booleanos (completada/pendiente)
- Múltiples tipos de filtrado
- Operaciones de eliminación
- Sistema de prioridades

## Análisis de Complejidad

### Operaciones y su Complejidad Temporal
- **Agregar al final:** O(n) - requiere recorrer hasta el último nodo
- **Mostrar lista:** O(n) - recorre todos los elementos
- **Buscar elemento:** O(n) - puede requerir recorrer toda la lista
- **Eliminar elemento:** O(n) - búsqueda + eliminación
- **Cambiar estado:** O(n) - búsqueda + modificación

### Complejidad Espacial
- **Espacio:** O(n) donde n es el número de tareas
- **Memoria adicional:** O(1) para operaciones (sin estructuras auxiliares)

## Conclusiones Académicas

### Ventajas de las Listas Simples Demostradas
1. **Flexibilidad:** Tamaño dinámico adaptable a necesidades
2. **Eficiencia en inserción:** Especialmente al inicio de la lista
3. **Gestión de memoria:** Solo se asigna memoria necesaria
4. **Simplicidad conceptual:** Fácil comprensión de la estructura

### Limitaciones Identificadas
1. **Acceso secuencial:** No hay acceso directo por índice
2. **Navegación unidireccional:** No se puede retroceder fácilmente
3. **Eficiencia en búsqueda:** Tiempo lineal para localizar elementos
4. **Eliminación costosa:** Requiere recorrido para encontrar elemento anterior

### Aplicaciones Prácticas
Este tipo de estructura es ideal para:
- Listas de reproducción musical
- Historial de navegación web
- Colas de impresión
- Sistemas de procesamiento secuencial
- Cualquier aplicación donde el orden y la secuencia sean importantes

## Recursos Técnicos

### Herramientas Utilizadas
- **Lenguaje:** Python 3.x
- **IDE Recomendado:** Programiz Online Compiler (según material de clase)
- **Paradigma:** Programación orientada a objetos
- **Estilo:** Código limpio y autodocumentado

### Archivos del Proyecto
- `main.py` - Archivo principal con toda la implementación
- `README.md` - Este documento de documentación

### Ejecución
```bash
python main.py
```

## Autor
Proyecto desarrollado como parte del taller de Listas Simples, con extensiones personales para demostrar comprensión completa de la estructura de datos.

---
*Este proyecto demuestra la aplicación práctica de conceptos teóricos de estructuras de datos, específicamente listas enlazadas simples, en un contexto real y funcional.*