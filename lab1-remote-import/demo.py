"""Демонстрация: сервер запускается отдельно из каталога rootserver."""

import sys

import activation_script  # регистрирует URL hook

REMOTE_URL = "http://127.0.0.1:8000"
sys.path.append(REMOTE_URL)

import myremotemodule
from student_package import calculator, greeting

print(myremotemodule.myfoo())
print("2 + 3 =", calculator.add(2, 3))
print(greeting.hello("Алексей"))

