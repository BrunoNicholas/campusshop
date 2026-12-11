import socket
import threading

import pytest
from werkzeug.serving import make_server

from campusshop.app import create_app


def _free_port():
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    sock.close()
    return port


@pytest.fixture(scope="session")
def base_url():
    app = create_app()
    server = make_server("127.0.0.1", _free_port(), app)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    host, port = server.server_address
    yield f"http://{host}:{port}"
    server.shutdown()


@pytest.fixture(scope="session")
def browser():
    pytest.importorskip("playwright.sync_api")
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import sync_playwright

    manager = sync_playwright().start()
    try:
        chromium = manager.chromium.launch(headless=True)
    except PlaywrightError as exc:
        manager.stop()
        pytest.skip(f"Chromium is not available for the UI tests: {exc}")
    yield chromium
    chromium.close()
    manager.stop()


@pytest.fixture
def page(browser):
    tab = browser.new_page()
    yield tab
    tab.close()
