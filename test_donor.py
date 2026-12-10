import unittest
from donor import validate_donor


class TestDonor(unittest.TestCase):

	def test_valid_donor(self):
		self.assertTrue(validate_donor("Riya", 22))

	def test_invalid_donor(self):
		self.assertFalse(validate_donor("", 22))


if __name__ == "__main__":
	unittest.main()
