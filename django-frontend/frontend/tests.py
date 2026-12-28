from django.test import SimpleTestCase

from .util import PatronLogin


class PatronLoginTests(SimpleTestCase):
    def test_retry_replaces_only_the_matching_session(self):
        patron = PatronLogin()
        original = patron.login('Alex', '101')
        same_name = patron.login('Alex', '202')
        same_id = patron.login('Sam', '101')

        replacement = patron.login('Alex', '101')

        self.assertFalse(patron.is_loggedin(original))
        self.assertTrue(patron.is_loggedin(same_name))
        self.assertTrue(patron.is_loggedin(same_id))
        self.assertEqual(patron.get_username(replacement), 'Alex')
        self.assertEqual(patron.get_libid(replacement), '101')
