from Crypto.Util.number import long_to_bytes

n = # Your n value has to be prime 
e = # e value
c = # c value

phi = n - 1
d = pow(e, -1, phi)
m = pow(c, d, n)
print(long_to_bytes(m))
