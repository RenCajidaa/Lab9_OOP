class Employee:
    REGULAR_HOURS = 160
    OVERTIME_RATE = 1.5

    def __init__(self, name, hourly_wage, hours_worked):
        self.name = name
        self.hourly_wage = hourly_wage
        self.hours_worked = hours_worked

    def base_salary(self):
        return self.hourly_wage * min(self.hours_worked, self.REGULAR_HOURS)

    def overtime_pay(self):
        extra = max(0, self.hours_worked - self.REGULAR_HOURS)
        return extra * self.hourly_wage * self.OVERTIME_RATE

    def total_salary(self):
        return self.base_salary() + self.overtime_pay()


def read_name(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Name cannot be empty.")


def read_positive(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Value cannot be negative.")
        except ValueError:
            print("Invalid input. Enter a number.")


def read_count(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value >= 1:
                return value
            print("Enter at least one employee.")
        except ValueError:
            print("Invalid input. Enter a whole number.")


def main():
    employees = []
    for i in range(1, read_count("Number of employees: ") + 1):
        print(f"\nEmployee {i}")
        name = read_name("  Name: ")
        wage = read_positive("  Hourly wage: ")
        hours = read_positive("  Total hours worked: ")
        employees.append(Employee(name, wage, hours))

    print("\n--- Payroll Report ---")
    for e in employees:
        line = f"{e.name}: hours={e.hours_worked:g}, base salary={e.base_salary():,.2f}"
        if e.overtime_pay() > 0:
            line += f", overtime pay={e.overtime_pay():,.2f}"
        line += f", total={e.total_salary():,.2f}"
        print(line)


if __name__ == "__main__":
    main()