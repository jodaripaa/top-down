"""
Stub para simulación de base de datos en pruebas.

Este módulo contiene la implementación stub de la capa de datos
para permitir pruebas unitarias sin dependencias externas.
"""


class DatabaseStub:
    """
    Stub que simula operaciones de base de datos.
    
    Implementa comportamientos predecibles para testing:
    - Libros con ID par están disponibles
    - Libros con ID impar no están disponibles
    - Todos los préstamos se registran exitosamente
    """
    
    def libro_disponible(self, libro_id: int) -> bool:
        """
        Simula verificación de disponibilidad de libro.
        
        Args:
            libro_id (int): ID del libro a verificar
            
        Returns:
            bool: True si el libro está disponible (ID par), False en caso contrario
        """
        # STUB: Comportamiento predecible - IDs pares están disponibles
        return libro_id % 2 == 0
    
    def registrar_prestamo(self, usuario_id: int, libro_id: int) -> bool:
        """
        Simula registro de préstamo en base de datos.
        
        Args:
            usuario_id (int): ID del usuario
            libro_id (int): ID del libro
            
        Returns:
            bool: True si el registro fue exitoso (siempre en el stub)
        """
        # STUB: Simula registro exitoso y muestra información para debugging
        print(f"[STUB DB] Préstamo registrado: Usuario={usuario_id}, Libro={libro_id}")
        return True