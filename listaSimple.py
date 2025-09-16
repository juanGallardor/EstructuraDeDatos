class Nodo:
    """Representa un nodo individual en la lista de tareas"""
    def __init__(self, descripcion, prioridad=1):
        self.descripcion = descripcion
        self.completada = False  # Estado inicial: pendiente
        self.prioridad = prioridad  # 1=Baja, 2=Media, 3=Alta
        self.siguiente = None

class ListaTareas:
    """Lista enlazada simple para gestionar tareas"""
    def __init__(self):
        self.cabeza = None
        self.contador = 0
    
    def agregar_tarea(self, descripcion, prioridad=1):
        """Agrega una nueva tarea al final de la lista"""
        nuevo_nodo = Nodo(descripcion, prioridad)
        
        if self.cabeza is None:
            self.cabeza = nuevo_nodo
        else:
            actual = self.cabeza
            while actual.siguiente is not None:
                actual = actual.siguiente
            actual.siguiente = nuevo_nodo
        
        self.contador += 1
        print(f"✓ Tarea '{descripcion}' agregada exitosamente")
    
    def mostrar_todas_tareas(self):
        """Muestra todas las tareas con su estado y prioridad"""
        if self.cabeza is None:
            print("📋 No hay tareas en la lista")
            return
        
        print("\n===== TODAS LAS TAREAS =====")
        actual = self.cabeza
        posicion = 1
        
        while actual is not None:
            estado = "✅ COMPLETADA" if actual.completada else "⏳ PENDIENTE"
            prioridad_texto = {1: "Baja", 2: "Media", 3: "Alta"}[actual.prioridad]
            
            print(f"{posicion}. {actual.descripcion}")
            print(f"   Estado: {estado}")
            print(f"   Prioridad: {prioridad_texto}")
            print("-" * 40)
            
            actual = actual.siguiente
            posicion += 1
    
    def mostrar_tareas_pendientes(self):
        """Muestra solo las tareas pendientes"""
        if self.cabeza is None:
            print("📋 No hay tareas en la lista")
            return
        
        print("\n===== TAREAS PENDIENTES =====")
        actual = self.cabeza
        posicion = 1
        hay_pendientes = False
        
        while actual is not None:
            if not actual.completada:
                prioridad_texto = {1: "Baja", 2: "Media", 3: "Alta"}[actual.prioridad]
                print(f"{posicion}. {actual.descripcion} (Prioridad: {prioridad_texto})")
                hay_pendientes = True
            actual = actual.siguiente
            posicion += 1
        
        if not hay_pendientes:
            print("🎉 ¡No hay tareas pendientes! Todo está completado.")
    
    def mostrar_tareas_completadas(self):
        """Muestra solo las tareas completadas"""
        if self.cabeza is None:
            print("📋 No hay tareas en la lista")
            return
        
        print("\n===== TAREAS COMPLETADAS =====")
        actual = self.cabeza
        posicion = 1
        hay_completadas = False
        
        while actual is not None:
            if actual.completada:
                prioridad_texto = {1: "Baja", 2: "Media", 3: "Alta"}[actual.prioridad]
                print(f"{posicion}. {actual.descripcion} (Prioridad: {prioridad_texto})")
                hay_completadas = True
            actual = actual.siguiente
            posicion += 1
        
        if not hay_completadas:
            print("📝 No hay tareas completadas aún.")
    
    def buscar_tarea(self, descripcion):
        """Busca una tarea por su descripción"""
        if self.cabeza is None:
            return None, 0
        
        actual = self.cabeza
        posicion = 1
        
        while actual is not None:
            if actual.descripcion.lower() == descripcion.lower():
                return actual, posicion
            actual = actual.siguiente
            posicion += 1
        
        return None, 0
    
    def cambiar_estado_tarea(self, descripcion):
        """Cambia el estado de una tarea entre pendiente y completada"""
        nodo, posicion = self.buscar_tarea(descripcion)
        
        if nodo is None:
            print(f"❌ No se encontró la tarea: '{descripcion}'")
            return False
        
        nodo.completada = not nodo.completada
        estado = "completada" if nodo.completada else "pendiente"
        print(f"✓ Tarea '{descripcion}' marcada como {estado}")
        return True
    
    def eliminar_tarea(self, descripcion):
        """Elimina una tarea específica de la lista"""
        if self.cabeza is None:
            print("📋 La lista está vacía")
            return False
        
        # Si es el primer nodo
        if self.cabeza.descripcion.lower() == descripcion.lower():
            self.cabeza = self.cabeza.siguiente
            self.contador -= 1
            print(f"✓ Tarea '{descripcion}' eliminada")
            return True
        
        # Buscar en el resto de la lista
        actual = self.cabeza
        while actual.siguiente is not None:
            if actual.siguiente.descripcion.lower() == descripcion.lower():
                actual.siguiente = actual.siguiente.siguiente
                self.contador -= 1
                print(f"✓ Tarea '{descripcion}' eliminada")
                return True
            actual = actual.siguiente
        
        print(f"❌ No se encontró la tarea: '{descripcion}'")
        return False
    
    def limpiar_completadas(self):
        """Elimina todas las tareas completadas"""
        if self.cabeza is None:
            print("📋 La lista está vacía")
            return
        
        eliminadas = 0
        
        # Eliminar nodos completados del inicio
        while self.cabeza is not None and self.cabeza.completada:
            self.cabeza = self.cabeza.siguiente
            eliminadas += 1
            self.contador -= 1
        
        # Eliminar nodos completados del resto
        if self.cabeza is not None:
            actual = self.cabeza
            while actual.siguiente is not None:
                if actual.siguiente.completada:
                    actual.siguiente = actual.siguiente.siguiente
                    eliminadas += 1
                    self.contador -= 1
                else:
                    actual = actual.siguiente
        
        if eliminadas > 0:
            print(f"✓ {eliminadas} tarea(s) completada(s) eliminada(s)")
        else:
            print("ℹ️ No hay tareas completadas para eliminar")
    
    def mostrar_estadisticas(self):
        """Muestra estadísticas de la lista de tareas"""
        if self.cabeza is None:
            print("📊 No hay datos para mostrar estadísticas")
            return
        
        total = self.contador
        completadas = 0
        pendientes = 0
        prioridades = {"Alta": 0, "Media": 0, "Baja": 0}
        
        actual = self.cabeza
        while actual is not None:
            if actual.completada:
                completadas += 1
            else:
                pendientes += 1
            
            prioridad_texto = {1: "Baja", 2: "Media", 3: "Alta"}[actual.prioridad]
            prioridades[prioridad_texto] += 1
            
            actual = actual.siguiente
        
        porcentaje = (completadas / total) * 100 if total > 0 else 0
        
        print("\n===== ESTADÍSTICAS =====")
        print(f"📊 Total de tareas: {total}")
        print(f"⏳ Tareas pendientes: {pendientes}")
        print(f"✅ Tareas completadas: {completadas}")
        print(f"📈 Porcentaje de completitud: {porcentaje:.1f}%")
        print(f"\n🎯 Distribución por prioridad:")
        print(f"   Alta: {prioridades['Alta']} tareas")
        print(f"   Media: {prioridades['Media']} tareas")
        print(f"   Baja: {prioridades['Baja']} tareas")

def mostrar_menu():
    """Muestra el menú principal"""
    print("\n" + "="*45)
    print("      GESTOR DE TAREAS PENDIENTES")
    print("="*45)
    print("1. Agregar nueva tarea")
    print("2. Mostrar todas las tareas")
    print("3. Mostrar solo tareas pendientes")
    print("4. Mostrar solo tareas completadas")
    print("5. Buscar tarea específica")
    print("6. Cambiar estado de tarea")
    print("7. Eliminar tarea")
    print("8. Limpiar tareas completadas")
    print("9. Estadísticas de tareas")
    print("0. Salir del programa")
    print("="*45)

def obtener_prioridad():
    """Obtiene la prioridad de la tarea del usuario"""
    while True:
        try:
            print("\nSelecciona la prioridad:")
            print("1. Baja")
            print("2. Media")
            print("3. Alta")
            prioridad = int(input("Prioridad (1-3): "))
            if prioridad in [1, 2, 3]:
                return prioridad
            else:
                print("❌ Por favor selecciona 1, 2 o 3")
        except ValueError:
            print("❌ Por favor ingresa un número válido")

def main():
    """Función principal del programa"""
    lista_tareas = ListaTareas()
    
    print("🎯 ¡Bienvenido al Gestor de Tareas!")
    print("Este sistema utiliza listas enlazadas simples para gestionar tus tareas.")
    
    while True:
        mostrar_menu()
        try:
            opcion = input("Selecciona una opción: ").strip()
            
            if opcion == "1":
                descripcion = input("📝 Descripción de la tarea: ").strip()
                if descripcion:
                    prioridad = obtener_prioridad()
                    lista_tareas.agregar_tarea(descripcion, prioridad)
                else:
                    print("❌ La descripción no puede estar vacía")
            
            elif opcion == "2":
                lista_tareas.mostrar_todas_tareas()
            
            elif opcion == "3":
                lista_tareas.mostrar_tareas_pendientes()
            
            elif opcion == "4":
                lista_tareas.mostrar_tareas_completadas()
            
            elif opcion == "5":
                descripcion = input("🔍 Descripción de la tarea a buscar: ").strip()
                if descripcion:
                    nodo, posicion = lista_tareas.buscar_tarea(descripcion)
                    if nodo:
                        estado = "completada" if nodo.completada else "pendiente"
                        prioridad_texto = {1: "Baja", 2: "Media", 3: "Alta"}[nodo.prioridad]
                        print(f"✓ Tarea encontrada en posición {posicion}")
                        print(f"  Estado: {estado}")
                        print(f"  Prioridad: {prioridad_texto}")
                    else:
                        print(f"❌ No se encontró la tarea: '{descripcion}'")
                else:
                    print("❌ Debes ingresar una descripción")
            
            elif opcion == "6":
                descripcion = input("🔄 Descripción de la tarea a cambiar: ").strip()
                if descripcion:
                    lista_tareas.cambiar_estado_tarea(descripcion)
                else:
                    print("❌ Debes ingresar una descripción")
            
            elif opcion == "7":
                descripcion = input("🗑️ Descripción de la tarea a eliminar: ").strip()
                if descripcion:
                    confirmacion = input(f"¿Estás seguro de eliminar '{descripcion}'? (s/N): ")
                    if confirmacion.lower() == 's':
                        lista_tareas.eliminar_tarea(descripcion)
                    else:
                        print("❌ Eliminación cancelada")
                else:
                    print("❌ Debes ingresar una descripción")
            
            elif opcion == "8":
                if lista_tareas.contador > 0:
                    confirmacion = input("¿Eliminar todas las tareas completadas? (s/N): ")
                    if confirmacion.lower() == 's':
                        lista_tareas.limpiar_completadas()
                    else:
                        print("❌ Operación cancelada")
                else:
                    print("📋 La lista está vacía")
            
            elif opcion == "9":
                lista_tareas.mostrar_estadisticas()
            
            elif opcion == "0":
                print("👋 ¡Gracias por usar el Gestor de Tareas!")
                print("💡 Recuerda: La productividad es clave para el éxito.")
                break
            
            else:
                print("❌ Opción no válida. Selecciona un número del 0 al 9.")
        
        except KeyboardInterrupt:
            print("\n\n👋 ¡Hasta luego!")
            break
        except Exception as e:
            print(f"❌ Error inesperado: {e}")

if __name__ == "__main__":
    main()