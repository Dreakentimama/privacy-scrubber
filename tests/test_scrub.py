import unittest
from scrub import restore, scrub

class ScrubTest(unittest.TestCase):
    def test_round_trip(self):
        text = "Mail a@example.com from 192.0.2.1, card 4111 1111 1111 1111"
        clean, found = scrub(text)
        self.assertNotIn("example.com", clean)
        self.assertIn("[CARD_1]", clean)
        self.assertEqual(restore(clean, found), text)

    def test_known_weakness(self):
        self.assertEqual(scrub("jane at example dot com")[1], {})
