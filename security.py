import re
import ast

class SecurityManager:
    """Менеджер безопасности для бота"""
    
    def __init__(self):
        self.whitelisted_builtins = {
            'abs', 'all', 'any', 'ascii', 'bin', 'bool', 'bytearray', 'bytes',
            'chr', 'classmethod', 'compile', 'complex', 'delattr', 'dict', 
            'dir', 'divmod', 'enumerate', 'filter', 'float', 'format', 'frozenset',
            'getattr', 'globals', 'hasattr', 'hash', 'hex', 'id', 'input', 'int',
            'isinstance', 'issubclass', 'iter', 'len', 'list', 'locals', 'map',
            'max', 'min', 'next', 'object', 'oct', 'ord', 'pow', 'print', 'range',
            'repr', 'reversed', 'round', 'set', 'setattr', 'slice', 'sorted',
            'staticmethod', 'str', 'sum', 'super', 'tuple', 'type', 'vars', 'zip'
        }
        
        self.forbidden_modules = {
            'os', 'sys', 'subprocess', 'socket', 'requests', 'urllib',
            'shutil', 'tempfile', 'marshal', 'imp', 'importlib',
            '__import__', 'eval', 'exec', 'compile', 'open', 'file'
        }
        
        self.allowed_modules = {
            'math', 'json', 'datetime', 'random', 'string',
            'collections', 'itertools', 're'
        }
    
    def create_safe_globals(self):
        """Создать безопасную глобальную область видимости"""
        safe_dict = {
            '__builtins__': {name: __builtins__[name] for name in self.whitelisted_builtins if name in __builtins__}
        }
        
        for module_name in self.allowed_modules:
            try:
                safe_dict[module_name] = __import__(module_name)
            except ImportError:
                pass
        
        return safe_dict
    
    def sanitize_input(self, code: str) -> dict:
        """Проверить безопасность кода"""
        issues = []
        
        for forbidden in self.forbidden_modules:
            if re.search(rf'\b{forbidden}\b', code):
                issues.append(f"❌ Запрещен модуль/функция: {forbidden}")
        
        try:
            tree = ast.parse(code)
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        if alias.name not in self.allowed_modules:
                            issues.append(f"❌ Запрещен импорт: {alias.name}")
                elif isinstance(node, ast.ImportFrom):
                    if node.module and node.module not in self.allowed_modules:
                        issues.append(f"❌ Запрещен импорт: {node.module}")
        except SyntaxError:
            pass
        
        return {
            "is_safe": len(issues) == 0,
            "issues": issues
        }
