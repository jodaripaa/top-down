"""
Stub para simulación de autenticación en pruebas.

Este módulo contiene la implementación stub del sistema de autenticación
para permitir pruebas unitarias sin dependencias externas.
"""


class AuthStub:
    """
    Stub que simula operaciones de autenticación.
    
    Implementa comportamientos predecibles para testing:
    - Usuarios con ID > 0 están autorizados
    - Usuario con ID 0 no está autorizado
    """
    
    def verificar_usuario(self, usuario_id: int) -> bool:
        """
        Simula verificación de autorización de usuario.
        
        Args:
            usuario_id (int): ID del usuario a verificar
            
        Returns:
            bool: True si el usuario está autorizado (ID > 0), False en caso contrario
        """
        # STUB: Comportamiento predecible - IDs positivos están autorizados
        autorizado = usuario_id > 0
        
        if autorizado:
            print(f"[STUB AUTH] Usuario {usuario_id} autorizado")
        else:
            print(f"[STUB AUTH] Usuario {usuario_id} NO autorizado")
            
        return autorizado