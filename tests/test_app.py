import json
import threading
import unittest
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer

from cloud_agent_starter.app import HealthHandler


class HealthHandlerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), HealthHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.port = cls.server.server_address[1]

    @classmethod
    def tearDownClass(cls) -> None:
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def test_health_returns_json_ok(self) -> None:
        connection = HTTPConnection("127.0.0.1", self.port)
        try:
            connection.request("GET", "/health")
            response = connection.getresponse()
            self.assertEqual(response.status, 200)
            self.assertEqual(response.getheader("Content-Type"), "application/json; charset=utf-8")
            self.assertEqual(json.loads(response.read()), {"status": "ok"})
        finally:
            connection.close()

    def test_unknown_route_returns_not_found(self) -> None:
        connection = HTTPConnection("127.0.0.1", self.port)
        try:
            connection.request("GET", "/missing")
            response = connection.getresponse()
            self.assertEqual(response.status, 404)
            response.read()
        finally:
            connection.close()


if __name__ == "__main__":
    unittest.main()
