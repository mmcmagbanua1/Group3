class Appointment:
    MAX_HOURS = 8

    def __init__(self, customer, service, hours, hourly_rate):
        self.customer = customer
        self.service = service
        self.hours = hours
        self.hourly_rate = hourly_rate

    def total_cost(self):
        return self.hours * self.hourly_rate

    def can_book(self):
        return 1 <= self.hours <= self.MAX_HOURS

    def __str__(self):
        return (
            f"Appointment({self.customer} - {self.service}, "
            f"{self.hours}h @ PHP {self.hourly_rate:.2f}/hr | Total: PHP {self.total_cost():.2f})"
        )

    def to_dict(self):
        return {
            "customer": self.customer,
            "service": self.service,
            "hours": self.hours,
            "hourly_rate": self.hourly_rate,
            "total_cost": self.total_cost(),
            "is_valid": self.can_book(),
        }


if __name__ == "__main__":
    # 1. Create three objects in a list
    appointments = [
        Appointment("Alyssa Reyes", "Aircon Cleaning", 2, 750.00),
        Appointment("Marco Santos", "Electrical Repair", 4, 900.00),
        Appointment("Bianca Cruz", "Full Home Deep Clean", 10, 600.00),
    ]

    # 2. Loop over the list and print using f-strings and dictionaries
    print("=== APPOINTMENT LIST ===")
    for index, appt in enumerate(appointments, start=1):
        print(f"[{index}] String: {appt}")
        print(f"[{index}] Dict:   {appt.to_dict()}\n")

    # 3. Test the business rule with one valid and one invalid case
    print("=== BUSINESS RULE VALIDATION (MAX 8 HOURS) ===")
    valid_case = appointments[0]
    invalid_case = appointments[2]

    for label, case in [("Valid Case", valid_case), ("Invalid Case", invalid_case)]:
        if case.can_book():
            print(
                f"{label} PASSED: {case.customer}'s {case.hours}-hour booking is allowed "
                f"(Total: PHP {case.total_cost():.2f})."
            )
        else:
            print(
                f"{label} REJECTED: {case.customer}'s {case.hours}-hour booking exceeds "
                f"the {Appointment.MAX_HOURS}-hour limit."
            )