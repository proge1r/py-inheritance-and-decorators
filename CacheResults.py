import functools

class CacheResults:
    def __init__(self, func):
        self.func = func
        self.cache = {}

    def __call__(self, *args, **kwargs):
        cache_key = (args, tuple(sorted(kwargs.items())))
        
        if cache_key in self.cache:
            print(f"[Cache] Returning cached result for {args}")
            return self.cache[cache_key]
        
        result = self.func(*args, **kwargs)
        self.cache[cache_key] = result
        return result

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return functools.partial(self.__call__, instance)