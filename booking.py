def book_appointment(doctor, slot, appointments, all_slots):
    available = []                          # N1
    for s in dict.fromkeys(all_slots):      # N2
        if (doctor, s) not in appointments: # N3
            available.append(s)             # N4
    if slot in available:                   # N5
        appointments.add((doctor, slot))    # N6
        return "Booked", []
    return "Rejected", available            # N7


if __name__ == "__main__":
    # TC-01: Dr A is already booked at 10:00
    booked = {("Dr A", "10:00")}
    print("TC-01:", book_appointment("Dr A", "10:00", booked, ["10:00", "11:00"]))
    # TC-02: 11:00 is free
    print("TC-02:", book_appointment("Dr A", "11:00", booked, ["10:00", "11:00"]))
    # TC-03: 11:00 was just booked, so a second request is rejected
    print("TC-03:", book_appointment("Dr A", "11:00", booked, ["10:00", "11:00"]))
