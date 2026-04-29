class DayOfWeek:
    def __init__(self, day):
        self.day = day

    def print_day(self):
        if self.day == 1:
            print("Sunday")
        elif self.day == 2:
            print("Monday")
        elif self.day == 3:
            print("Tuesday")
        elif self.day == 4:
            print("Wednesday")
        elif self.day == 5:
            print("Thursday")
        elif self.day == 6:
            print("Friday")
        elif self.day == 7:
            print("Saturday")
        elif self.day == 0:
            print("Weekend")
        else:
            print("Invalid")


# Main code
n = int(input())

d = DayOfWeek(n)
d.print_day()


