import unittest
from codepilotx.core import validate_paths
class PatchTests(unittest.TestCase):
 def test_accepts_normal_and_new_file_paths(self):
  self.assertEqual(validate_paths('diff --git a/src/a.py b/src/a.py\n--- a/src/a.py\n+++ b/src/a.py'),['a/src/a.py','b/src/a.py'])
 def test_rejects_parent_traversal(self):
  with self.assertRaisesRegex(ValueError,'unsafe'):validate_paths('diff --git a/../../secret b/../../secret')
 def test_rejects_binary_diff(self):
  with self.assertRaisesRegex(ValueError,'binary'):validate_paths('GIT binary patch')
