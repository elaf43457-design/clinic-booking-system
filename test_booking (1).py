import unittest

from booking import book_appointment


class TestBookAppointment(unittest.TestCase):
    def check(self, slot, booked, all_slots, expected, booked_after):
        result = book_appointment("Dr A", slot, booked, all_slots)
        self.assertEqual(result, expected)
        self.assertEqual(booked, booked_after)

    def test_tc01_reject_booked_slot(self):
        taken = ("Dr A", "10:00")
        self.check("10:00", {taken}, ["10:00", "11:00"],
                   ("Rejected", ["11:00"]), {taken})

    def test_p1_no_slots(self):
        self.check("10:00", set(), [], ("Rejected", []), set())

    def test_p2_only_slot_booked(self):
        taken = ("Dr A", "10:00")
        self.check("10:00", {taken}, ["10:00"], ("Rejected", []), {taken})

    def test_p3_free_slot(self):
        self.check("10:00", set(), ["10:00"],
                   ("Booked", []), {("Dr A", "10:00")})

    def test_p4_slot_not_listed(self):
        self.check("12:00", set(), ["10:00"], ("Rejected", ["10:00"]), set())

    def test_duplicate_slot_suggested_once(self):
        taken = ("Dr A", "10:00")
        self.check("10:00", {taken}, ["10:00", "11:00", "11:00"],
                   ("Rejected", ["11:00"]), {taken})


if __name__ == "__main__":
    unittest.main(verbosity=2)
