"""Garante que o pacote instala e que todas as partes são importáveis."""

from importlib import import_module

import pytest


@pytest.mark.parametrize(
    "parte", ["api", "executor", "medidor", "estimador", "persistencia"]
)
def test_parte_importavel(parte: str) -> None:
    assert import_module(f"bigolab.{parte}").__doc__
