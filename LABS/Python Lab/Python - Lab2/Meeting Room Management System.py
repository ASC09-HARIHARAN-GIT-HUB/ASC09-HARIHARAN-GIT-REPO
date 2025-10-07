class MeetingRoom:
    def __init__(self, room_id, capacity, floor_location):
        self.room_id = room_id
        self.capacity = capacity
        self.floor_location = floor_location

class ZoomMeetingRoom(MeetingRoom):
    def __init__(self, room_id, capacity, floor_location, zoom_device_id, zoom_account_id):
        super().__init__(room_id, capacity, floor_location)
        self.zoom_device_id = zoom_device_id
        self.zoom_account_id = zoom_account_id

class Booking:
    def __init__(self, employee_id, room, meeting_date, meeting_time, duration):
        self.employee_id = employee_id
        self.room = room
        self.meeting_date = meeting_date
        self.meeting_time = meeting_time
        self.duration = duration

class BookingSystem:
    def __init__(self):
        self.bookings_by_date = {}

    def add_booking(self, booking):
        date = booking.meeting_date
        if date not in self.bookings_by_date:
            self.bookings_by_date[date] = []
        self.bookings_by_date[date].append(booking)

    def get_bookings_by_date(self, date):
        return self.bookings_by_date.get(date, [])

room_a = MeetingRoom("MR-101", 8, "3rd Floor")
room_b = ZoomMeetingRoom("ZR-202", 16, "5th Floor", "ZD-778", "ZACC-901")

booking1 = Booking("emp_102", room_a, "2025-10-09", "09:00", "1h")
booking2 = Booking("emp_203", room_b, "2025-10-09", "10:30", "2h")

booking_system = BookingSystem()
booking_system.add_booking(booking1)
booking_system.add_booking(booking2)

results = booking_system.get_bookings_by_date("2025-10-09")
for booking in results:
    print(booking.employee_id, booking.room.room_id, booking.meeting_time, booking.duration)
