from Car import Car
from Boat import Boat
from AmphibiousVehicle import AmphibiousVehicle
from Library import Library
from Book import Book
from MathOperations import MathOperations

def main():
    # --- Task 1: Engine, Vehicle, Car, Boat and Amphibious ---
    print("--- Task 1 ---")
    
    amphibian = AmphibiousVehicle(model="HydroCar X", max_speed=120, boat_type="Motorboat")
    
    print("State: On Land")
    amphibian.is_on_land = True
    amphibian.drive()
    
    print("\nState: On Water")
    amphibian.is_on_land = False
    amphibian.drive()
    print("-" * 30)

    # --- Task 2: Library and Books ---
    print("\n--- Task 2 ---")
    
    lib = Library()
    b1 = Book("Fahrenheit 451", 256)
    b2 = Book("The Great Gatsby", 180)
    b3 = Book("Moby Dick", 635)

    lib += b1
    lib.add_book(b2)
    lib += b3
    
    print(f"Library status: {len(lib)} books available.")
    print(f"Is '{b1.title}' in library? {b1 in lib}")
    
    if b3 > b2:
        print(f"'{b3.title}' is thicker than '{b2.title}' ({b3.pages} vs {b2.pages} pages).")
    
    lib -= b1
    print(f"After removing '{b1.title}', books left: {len(lib)}")
    print("-" * 30)

    # --- Task 3: Class Decorator ---
    print("\n--- Task 3 ---")
    
    math_ops = MathOperations()
    
    print("First call (Calculation):")
    result1 = math_ops.heavy_computation(15, 25)
    print(f"Result: {result1}")
    
    print("\nSecond call with same args (Should be Cached):")
    result2 = math_ops.heavy_computation(15, 25)
    print(f"Result: {result2}")
    
    print("\nThird call with different args:")
    result3 = math_ops.heavy_computation(5, 5)
    print(f"Result: {result3}")
    print("-" * 30)

if __name__ == "__main__":
    main()