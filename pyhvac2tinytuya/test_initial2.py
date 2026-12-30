from pyhvac2tinytuya import convert2pronto, convert_pronto2headkey

# Convert to 'PRONTO' format
pronto = convert2pronto('Midea', 'COOLIX protocol', True, 'cool', 23, 'auto')
print(pronto)
# Output:
# 0000 006D 0064 ... 003F 0015 0FA2

# Convert to 'head/key' pair (from PRONTO)
head, key = convert_pronto2headkey(pronto)
print(head)
# Output:
# 010ED80000000000050015003F00AD00C70F9F
print(key)
# Output:
# 01$$0030B24DBF4050AF@%$$0030B24DBF4050AF@^
