class Membership:

    # a constructor that initializes 3 attributes
    def __init__(self, memberId="", memberName="", isActive=True):
        self.memberId = memberId                        # attribute 1
        self.memberName = memberName                    # attribute 2
        self.isActive = isActive                        # attribute 3

    # a method that uses two attributes to perform a calculation
    def renewMembership(self):
        self.isActive = True
        return "Membership renewed!"

    # a method that calls another method to perform a calculation
    def getMemberStatus(self):
        if self.isActive:
            return f"{self.memberName} (ID: {self.memberId}) is ACTIVE"
        else:
            return f"{self.memberName} (ID: {self.memberId}) is INACTIVE"

    def __str__(self):
        return f"{self.memberName} ({self.memberId}) - Active: {self.isActive}"