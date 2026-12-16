import logging

import pytest
from prefect.testing.utilities import prefect_test_harness


@pytest.fixture(autouse=True, scope="session")
def prefect_isolé():
    """Les flows tournent sur une base Prefect temporaire et isolée, sans serveur HTTP local
    (évite les conflits de port, par exemple avec l'API sur 8000)."""
    with prefect_test_harness():
        yield


logging.getLogger("prefect").setLevel(logging.WARNING)   # moins de bruit à la fermeture
