class MyCalendarTwo:

    def __init__(self):
        self.bookings=[]
        self.overlaps=[]

    def book(self, startTime: int, endTime: int) -> bool:
        for s, e in self.overlaps:
            if(max(startTime,s)<min(endTime,e)):
                return False

        for s, e in self.bookings:
            if(max(startTime,s)<min(endTime, e)):
                self.overlaps.append((max(startTime, s), min(endTime, e)))
        self.bookings.append((startTime, endTime))
        return True


# Your MyCalendarTwo object will be instantiated and called as such:
# obj = MyCalendarTwo()
# param_1 = obj.book(startTime,endTime)