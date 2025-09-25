class Address:
    def __init__(self, line1, line2, city, zip_code):
        self.line1 = line1
        self.line2 = line2
        self.city = city
        self.zip_code = zip_code

    def validate(self):
        """Simple validation: all fields must be non-empty"""
        return all([self.line1, self.line2, self.city, self.zip_code])

    def __str__(self):
        return f"{self.line1}, {self.line2}, {self.city} - {self.zip_code}"