"""Демонстрация удалённого импорта, запускаемая одной кнопкой в VS Code."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import sys
from threading import Thread

import activation_script  # регистрирует URL hook


rootserver = Path(__file__).with_name("rootserver")
handler = partial(SimpleHTTPRequestHandler, directory=str(rootserver))
server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
thread = Thread(target=server.serve_forever, daemon=True)
thread.start()

try:
    remote_url = f"http://127.0.0.1:{server.server_port}"
    sys.path.append(remote_url)

    import myremotemodule
    from student_package import calculator, greeting

    print(myremotemodule.myfoo())
    print("2 + 3 =", calculator.add(2, 3))
    print(greeting.hello("Алексей"))
finally:
    server.shutdown()
    server.server_close()

