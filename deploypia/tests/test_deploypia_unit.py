import os
import unittest
from unittest import mock

from deploypia import Deploypia, create_client, DeploypiaApiError, url

ID = "11111111-2222-3333-4444-555555555555"
ROW = {"id": ID, "folder": "blog", "key": "k", "name": "a.png", "content_type": "image/png", "size": 3, "width": 1, "height": 1, "created_at": "2026-12-19T00:00:00Z"}


def response(status, body):
    r = mock.Mock()
    r.ok = status < 400
    r.status_code = status
    r.content = b"x" if body is not None else b""
    r.json.return_value = body
    return r


class Tests(unittest.TestCase):
    def client(self, status, body):
        s = mock.Mock()
        s.request.return_value = response(status, body)
        return Deploypia("spt_key", session=s), s

    def test_url(self):
        self.assertEqual(url(ID), "https://www.deploypia.com/api/v1/storage/d/" + ID)
        self.assertTrue(url(ID, w=400, h=300, fit="cover", format="webp").endswith("?w=400&h=300&fit=cover&format=webp"))

    def test_upload(self):
        d, s = self.client(201, ROW)
        f = d.storage.upload(b"abc", folder="blog", name="a.png")
        self.assertEqual((f["id"], f["size"], f["type"]), (ID, 3, "image/png"))
        args, kw = s.request.call_args
        self.assertEqual(args[:2], ("POST", "https://www.deploypia.com/api/v1/storage/files"))
        self.assertEqual(kw["headers"]["Authorization"], "Bearer spt_key")
        self.assertEqual(kw["data"], {"name": "a.png", "folder": "blog"})

    def test_list_move_delete_token(self):
        d, s = self.client(200, {"items": [ROW], "total": 1, "limit": 50, "offset": 0})
        self.assertEqual(d.storage.list(folder="blog")["items"][0]["id"], ID)
        self.assertEqual(s.request.call_args[1]["params"], {"folder": "blog"})
        d, s = self.client(200, dict(ROW, folder="news"))
        self.assertEqual(d.storage.move(ID, "news")["folder"], "news")
        self.assertEqual(s.request.call_args[1]["json"], {"folder": "news"})
        d, s = self.client(204, None)
        d.storage.delete(ID)
        self.assertEqual(s.request.call_args[0][0], "DELETE")
        d, s = self.client(201, {"token": "spu_x"})
        self.assertEqual(d.storage.create_upload_token(folder="a", ttl_seconds=60)["token"], "spu_x")
        self.assertEqual(s.request.call_args[1]["json"], {"folder": "a", "ttl_seconds": 60})

    def test_error(self):
        d, _ = self.client(402, {"error": "Save a card to start using Storage"})
        with self.assertRaises(DeploypiaApiError) as c:
            d.storage.upload(b"x")
        self.assertEqual(c.exception.status, 402)
        self.assertEqual(c.exception.body, {"error": "Save a card to start using Storage"})

    def test_create_client(self):
        self.assertEqual(create_client("k", base_url="https://x.test/api/v1/").base_url, "https://x.test/api/v1")


if __name__ == "__main__":
    unittest.main()
