class Contact:
    def __init__(self, name: str, phone_number: str, email: str = "", address: str = "",
     description: str = ""):
        self.name = name
        self.phone_number = phone_number
        self.email = email
        self.address = address
        self.description = description

    def ToDictionary():
        return {
            "name": self.name,
            "phone_number": self.phone_number,
            "email": self.email,
            "address": self.address,
            "description": self.description
        }