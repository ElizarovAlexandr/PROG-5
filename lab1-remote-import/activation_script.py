"""Загрузчик модулей и пакетов по HTTP."""

from __future__ import annotations

import re
import sys
from importlib.abc import Loader, PathEntryFinder
from importlib.util import spec_from_loader
from urllib.parse import urljoin, urlparse

import requests


REQUEST_TIMEOUT = (2, 10)
_PYTHON_NAME = re.compile(r"^[A-Za-z_]\w*$")


def _get(url: str) -> requests.Response:
    """Получает URL и превращает сетевые ошибки в понятную ошибку подключения."""
    try:
        response = requests.get(url, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        return response
    except requests.RequestException as error:
        raise RuntimeError(f"Не удалось подключиться к удалённому хосту {url}: {error}") from error


def _module_names(html: str) -> set[str]:
    """Извлекает имена Python-модулей из обычного HTML-листинга."""
    names = set()
    for filename in re.findall(r"href=[\"']([^\"']+\.py)(?:\?[^\"']*)?[\"']", html, re.I):
        name = filename.rsplit("/", 1)[-1][:-3]
        if _PYTHON_NAME.fullmatch(name) and name != "__init__":
            names.add(name)
    return names


class URLLoader(Loader):
    """Скачивает исходный код модуля и выполняет его в объекте модуля."""

    def create_module(self, spec):
        return None

    def exec_module(self, module):
        origin = module.__spec__.origin
        response = _get(origin)
        try:
            code = compile(response.content, origin, "exec")
        except SyntaxError as error:
            raise ImportError(f"Ошибка в удалённом модуле {origin}: {error}") from error
        exec(code, module.__dict__)


class URLFinder(PathEntryFinder):
    """Ищет модули и пакеты в одном HTTP-каталоге."""

    def __init__(self, base_url: str, available: set[str]):
        self.base_url = base_url.rstrip("/")
        self.available = available

    def _is_package(self, name: str) -> bool:
        init_url = f"{self.base_url}/{name}/__init__.py"
        try:
            response = requests.head(
                init_url, timeout=REQUEST_TIMEOUT, allow_redirects=True
            )
            if response.status_code in (405, 501):
                response = requests.get(init_url, timeout=REQUEST_TIMEOUT, stream=True)
            return response.status_code == 200
        except requests.RequestException:
            return False

    def find_spec(self, name: str, target=None):
        short_name = name.rpartition(".")[2]
        if self._is_package(short_name):
            package_url = f"{self.base_url}/{short_name}"
            spec = spec_from_loader(
                name,
                URLLoader(),
                origin=f"{package_url}/__init__.py",
                is_package=True,
            )
            spec.submodule_search_locations = [package_url]
            return spec
        if short_name in self.available:
            origin = f"{self.base_url}/{short_name}.py"
            return spec_from_loader(name, URLLoader(), origin=origin)
        return None


def url_hook(path_entry: str):
    """Создаёт искатель для HTTP(S)-элемента sys.path."""
    parsed = urlparse(path_entry)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ImportError
    base_url = path_entry.rstrip("/")
    response = _get(base_url)
    return URLFinder(base_url, _module_names(response.text))


                                                               
if url_hook not in sys.path_hooks:
    sys.path_hooks.append(url_hook)
    sys.path_importer_cache.clear()


