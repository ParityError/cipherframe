            raise ValueError(f'key must be {KEY_LEN} bytes')

def constant_time_eq(a: bytes, b: bytes) -> bool:
