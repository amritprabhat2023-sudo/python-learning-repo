"""
@property lets you expose a method as if it were a plain attribute --
giving you validation/computation on read/write WITHOUT forcing callers
to use get_x()/set_x() method-call syntax.
"""


class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius  # store the real value with a leading underscore

    @property
    def celsius(self):
        # This runs when someone does `temp.celsius` (looks like a plain read).
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        # This runs when someone does `temp.celsius = value` -- we can validate!
        if value < -273.15:
            raise ValueError("Temperature below absolute zero is impossible")
        self._celsius = value

    @property
    def fahrenheit(self):
        # A "computed" read-only property -- no setter defined below,
        # so `temp.fahrenheit = 100` would raise AttributeError.
        return self._celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        # Optional: we CAN allow setting via Fahrenheit too, converting internally.
        self.celsius = (value - 32) * 5 / 9

    @celsius.deleter
    def celsius(self):
        print("Resetting temperature to 0 (deleted).")
        self._celsius = 0


if __name__ == "__main__":
    t = Temperature(25)
    print(f"Celsius: {t.celsius}")
    print(f"Fahrenheit (computed): {t.fahrenheit}")

    t.celsius = 30  # goes through the setter's validation
    print(f"After t.celsius = 30 -> Fahrenheit: {t.fahrenheit}")

    t.fahrenheit = 212  # setter converts and stores as celsius internally
    print(f"After t.fahrenheit = 212 -> Celsius: {t.celsius}")

    try:
        t.celsius = -500  # violates validation
    except ValueError as e:
        print(f"Blocked as expected: {e}")

    del t.celsius  # calls the deleter
    print(f"Celsius after delete: {t.celsius}")

    print("\nKey benefit: callers write `t.celsius = 30`, plain attribute syntax,")
    print("but validation logic runs behind the scenes -- best of both worlds.")
