import unittest
from fastapi.testclient import TestClient
from app import app
class API(unittest.TestCase):
    def test_review(self):
        c=TestClient(app)
        self.assertEqual(c.post('/review',json={'text':'emergency drill'}).json(),{'human_review_suggested':True})
        self.assertEqual(c.post('/review',json={}).status_code,422)
