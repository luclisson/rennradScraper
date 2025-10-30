class Bike:
    def __init__(self, title=None, price=None, location=None, date=None, link=None):
        self.title = title
        self.price = price
        self.location = location
        self.date = date
        self.link = link
    
    def __str__(self):
        return f"{self.title} - ${self.price} ({self.location}) - {self.date} - {self.link}"
    
    def __repr__(self):
        return f"Bike(title='{self.title}', price={self.price}, location='{self.location}', date='{self.date}', link='{self.link}')"