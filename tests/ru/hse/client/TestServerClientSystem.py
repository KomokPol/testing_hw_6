import os
import time
import pytest
from subprocess import Popen, PIPE, STDOUT, TimeoutExpired
from pathlib import Path
from uuid import uuid4

from ru.hse.client.Client import Client


def _wait_server(process, log_path: Path, timeout_s: float = 30.0) -> None:
    deadline = time.monotonic() + timeout_s
    ready_message = "Server is running on http://localhost:7000"
    while time.monotonic() < deadline:
        log = log_path.read_text(encoding="utf-8", errors="replace")
        exit_code = process.poll()
        if exit_code is not None:
            raise RuntimeError(
                f"Server exited with code {exit_code} before readiness\n{log}"
            )
        if ready_message in log:
            return
        time.sleep(0.1)
    log = log_path.read_text(encoding="utf-8", errors="replace")
    raise RuntimeError(f"Server routes were not ready within {timeout_s}s\n{log}")


class TestServerClientSystem:
    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self):
        server_url = os.getenv("SERVER_URL")
        if server_url:
            yield "external-server"
            return

        project_root = Path(__file__).resolve().parents[4]
        server_dir = project_root / "server"
        jar_path = server_dir / "HomeTask04Java.jar"

        log_path = project_root / "reports" / "server.log"
        log_path.parent.mkdir(parents=True, exist_ok=True)
        with log_path.open("w", encoding="utf-8") as log:
            process = Popen(
                ["java", "-jar", jar_path.name],
                cwd=str(server_dir),
                stdin=PIPE,
                stdout=log,
                stderr=STDOUT,
                text=True,
            )
            try:
                _wait_server(process, log_path, timeout_s=30)
                yield "local-server"
            finally:
                try:
                    if process.poll() is None and process.stdin:
                        process.stdin.write("stop\n")
                        process.stdin.flush()
                    process.wait(timeout=5)
                except (OSError, TimeoutExpired):
                    process.terminate()
                    try:
                        process.wait(timeout=3)
                    except TimeoutExpired:
                        process.kill()
                        process.wait(timeout=3)
                finally:
                    if process.stdin:
                        process.stdin.close()

    def setup_method(self):
        self.client = Client(os.getenv("SERVER_URL", "http://localhost:7000"), None)

    def test_client_register_success(self):
        # arrange
        rand_value = uuid4().hex
        login = f"register_{rand_value}"

        # act
        account = self.client.register(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None

        self.client.logout(account)

    def test_client_login_success(self):
        # arrange
        rand_value = uuid4().hex
        login = f"relogin_{rand_value}"
        account = self.client.register(login, "somePassword")
        self.client.logout(account)

        # act
        account = self.client.login(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None

        self.client.logout(account)
