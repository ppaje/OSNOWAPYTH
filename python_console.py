import sys
import io
import time
from contextlib import redirect_stdout, redirect_stderr
from security import SecurityManager

class TimeoutException(Exception):
    pass

class MemoryLimitException(Exception):
    pass

class PythonConsole:
    def __init__(self):
        self.security = SecurityManager()
        self.local_vars = self.security.create_safe_globals()
        self.max_execution_time = 5
        self.max_output_length = 2000
        self.execution_count = 0
        
    def reset_console(self):
        """Сброс состояния консоли"""
        self.local_vars = self.security.create_safe_globals()
        self.execution_count = 0
        return "🔄 Консоль сброшена! Все переменные очищены."

    def execute(self, code: str) -> str:
        """Безопасное выполнение Python кода"""
        if not code.strip():
            return "Введите код для выполнения"
        
        self.execution_count += 1
        
        security_check = self.security.sanitize_input(code)
        if not security_check["is_safe"]:
            issues = security_check["issues"][:3]
            return "❌ **Обнаружены проблемы с безопасностью:**\n" + "\n".join(issues)
        
        if len(code) > 1000:
            return "❌ Код слишком длинный (максимум 1000 символов)"

        try:
            return self._execute_safely(code)
        except Exception as e:
            return f"❌ Ошибка выполнения: {str(e)}"

    def _execute_safely(self, code: str) -> str:
        """Безопасное выполнение кода"""
        stdout = io.StringIO()
        stderr = io.StringIO()
        
        result = None
        
        try:
            with redirect_stdout(stdout), redirect_stderr(stderr):
                try:
                    result = eval(code, self.local_vars)
                except SyntaxError:
                    exec(code, self.local_vars)
                    result = None
                
            output = stdout.getvalue()
            error_output = stderr.getvalue()
            
            return self._format_result(code, output, error_output, result)
            
        except Exception as e:
            return f"❌ Ошибка выполнения: {str(e)}"

    def _format_result(self, code: str, output: str, error_output: str, result) -> str:
        """Форматирование результата"""
        response = f"```python\n>>> {code}\n"
        
        if output:
            response += output
        
        if error_output:
            response += f"Ошибка: {error_output}\n"
        
        if result is not None:
            response += str(result)
        elif not output and not error_output:
            response += "✅ Выполнено успешно"
        
        response += "\n```"
        
        if len(response) > self.max_output_length:
            response = response[:self.max_output_length] + "\n... (вывод обрезан)"
        
        return response
