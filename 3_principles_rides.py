# PRINCIPLES - Uber / Bolt Rides
# Main idea: One parent, many children, same method, different result

# PARENT CLASS: Defines WHAT every ride must do
class Ride:
    def __init__(self, distance, base_fare=5.0):
        self._distance = distance   # _ = private, protected (Encapsulation)
        self._base_fare = base_fare # _ = private, protected

    # MAIN: Controlled access - read only via @property
    @property
    def distance(self): return self._distance
    @property
    def base_fare(self): return self._base_fare

    # MAIN: Abstraction - Parent says "you MUST calculate fare"
    # But doesn't say HOW. Children decide.
    def calculate_fare(self):
        raise NotImplementedError("Subclasses must implement this method")

# CHILDREN: Inheritance - (Ride) means "reuse everything from Ride"
# Polymorphism - Same method name, different formula
class CarRide(Ride):
    def calculate_fare(self):
        return self.base_fare + (self.distance * 1.5) # Car formula

class BikeRide(Ride):
    def calculate_fare(self):
        return self.base_fare + (self.distance * 0.8) # Bike formula - cheapest

class TruckRide(Ride):
    def calculate_fare(self):
        return self.base_fare + (self.distance * 2.0) # Truck formula - most expensive

# Logger - Separate job, just prints. Don't focus on this.
class RideLogger:
    @staticmethod
    def log_ride(ride_type, distance, fare):
        print(f"Ride: {ride_type}, {distance} miles, Fare: ${fare:.2f}")

# MAIN: One function works for ALL ride types - DRY, don't repeat yourself
def process_ride(ride):
    fare = ride.calculate_fare() # Polymorphism happens here
    RideLogger.log_ride(type(ride).__name__, ride.distance, fare)

# RUN: Same call, 3 different answers
process_ride(CarRide(10))   # $20.00
process_ride(BikeRide(5))   # $9.00
process_ride(TruckRide(15)) # $35.00