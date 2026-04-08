"""Plugin interfaces and registry."""
from __future__ import annotations

from collections.abc import Iterable
from typing import Protocol

from fastapi import FastAPI


class ServioPlugin(Protocol):
    """Protocol for Servio plugins."""

    def setup(self, app: FastAPI) -> None: ...
    async def startup(self, app: FastAPI) -> None: ...
    async def shutdown(self, app: FastAPI) -> None: ...


class PluginRegistry:
    """Holds and drives plugin lifecycle."""

    def __init__(self, plugins: Iterable[ServioPlugin] | None = None) -> None:
        self._plugins = list(plugins or [])

    def setup(self, app: FastAPI) -> None:
        for plugin in self._plugins:
            if hasattr(plugin, "setup"):
                plugin.setup(app)

    async def startup(self, app: FastAPI) -> None:
        for plugin in self._plugins:
            if hasattr(plugin, "startup"):
                await plugin.startup(app)

    async def shutdown(self, app: FastAPI) -> None:
        for plugin in reversed(self._plugins):
            if hasattr(plugin, "shutdown"):
                await plugin.shutdown(app)
