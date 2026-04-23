from CacheResults import CacheResults

class MathOperations:
    @CacheResults
    def heavy_computation(self, x, y):
        print(f"[Compute] Calculating {x} + {y}...")
        return x + y

math = MathOperations()

print(math.heavy_computation(10, 5))
print(math.heavy_computation(10, 5))
print(math.heavy_computation(20, 30))