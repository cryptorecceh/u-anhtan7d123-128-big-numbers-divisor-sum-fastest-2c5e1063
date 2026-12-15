from collections import Counter
from math import gcd, isqrt
from os import listdir

P = []
for i in range(2, 1000):
    if all(i % p for p in P if p * p <= i):
        P.append(i)

def prime(n):
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in P[:12]:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def rho(n):
    for c in range(1 + n % 89, 500):
        y = x = ys = 2
        r = q = g = 1
        while g == 1 and r < 2097152:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == 1:
            continue
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g < n:
            return g

def fac(n, out):
    if prime(n):
        out.append(n)
        return
    r = isqrt(n)
    if r * r == n:
        fac(r, out)
        fac(r, out)
        return
    d = rho(n)
    fac(d, out)
    fac(n // d, out)

def sigma(x):
    n = x
    fs = []
    for p in P:
        if p * p > n:
            break
        while n % p == 0:
            fs.append(p)
            n //= p
    if n > 1:
        if p * p > n:
            fs.append(n)
        else:
            fac(n, fs)
    total = 1
    for p, e in Counter(fs).items():
        total *= (p ** (e + 1) - 1) // (p - 1)
    return total

def main():
    try:
        name = listdir('/input')[0]
        data = open('/input/' + name, 'rb').read()
    except Exception:
        name = None
        data = open(0, 'rb').read()
    nums = list(map(int, data.split()))
    cache = {}
    out = []
    for x in nums[1:1 + nums[0]]:
        if x not in cache:
            cache[x] = sigma(x)
        out.append(str(cache[x]))
    text = '\n'.join(out) + '\n'
    if name:
        open('/output/' + name[:-3] + '.out', 'w').write(text)
    else:
        print(text, end='')

main()
