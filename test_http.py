CASES = ('early', 'later')
import json
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from api.demo import handler
from engine import run

class HttpTests(unittest.TestCase):
    def test_predefined_cases_and_rejection(self):
        server = ThreadingHTTPServer(('127.0.0.1',0),handler)
        thread = threading.Thread(target=server.serve_forever,daemon=True); thread.start()
        try:
            url=f'http://127.0.0.1:{server.server_port}/api/demo?case='
            for case in CASES:
                with urllib.request.urlopen(url+case) as response:
                    self.assertEqual(json.load(response),run(case))
            with self.assertRaises(urllib.error.HTTPError) as error:
                urllib.request.urlopen(url+'unknown')
            self.assertEqual(error.exception.code,400)
        finally:
            server.shutdown(); server.server_close(); thread.join()
if __name__ == '__main__': unittest.main()
