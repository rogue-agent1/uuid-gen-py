import random, time, hashlib
def uuid4():
    b = [random.randint(0, 255) for _ in range(16)]
    b[6] = (b[6] & 0x0f) | 0x40  # version 4
    b[8] = (b[8] & 0x3f) | 0x80  # variant
    h = "".join(f"{x:02x}" for x in b)
    return f"{h[:8]}-{h[8:12]}-{h[12:16]}-{h[16:20]}-{h[20:]}"
def uuid1():
    ts = int((time.time() + 12219292800) * 1e7)
    time_low = ts & 0xFFFFFFFF
    time_mid = (ts >> 32) & 0xFFFF
    time_hi = ((ts >> 48) & 0x0FFF) | 0x1000
    clock_seq = random.randint(0, 0x3FFF) | 0x8000
    node = random.getrandbits(48) | 0x010000000000
    return f"{time_low:08x}-{time_mid:04x}-{time_hi:04x}-{clock_seq:04x}-{node:012x}"
def uuid5(namespace, name):
    h = hashlib.sha1(namespace.encode() + name.encode()).hexdigest()
    b = list(bytes.fromhex(h[:32]))
    b[6] = (b[6] & 0x0f) | 0x50
    b[8] = (b[8] & 0x3f) | 0x80
    h2 = "".join(f"{x:02x}" for x in b)
    return f"{h2[:8]}-{h2[8:12]}-{h2[12:16]}-{h2[16:20]}-{h2[20:32]}"
def demo():
    random.seed(42)
    print(f"UUID v4: {uuid4()}")
    print(f"UUID v4: {uuid4()}")
    print(f"UUID v1: {uuid1()}")
    print(f"UUID v5: {uuid5('dns', 'example.com')}")
if __name__ == "__main__": demo()
