import unittest

from dbq.database import SessionFactory
from dbq.models import Material


class TestMaterial(unittest.TestCase):
    def test_part_cost(self):
        self.assertEqual(Material.part_cost(1570,5500,30, 15.29), 60089.7)
        self.assertEqual(Material.part_cost(1030,3500,25, 18.2), 44590.0)
        self.assertEqual(Material.part_cost(3000,3000,30, 17.67), 53010.0)