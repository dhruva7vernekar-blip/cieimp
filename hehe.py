import sys


name = "xyz"
manufacturedate = "01-01-2020"
expirydate = "01-01-2025"
batchnumber = "000"


if len(sys.argv) >= 4:
    name = sys.argv[1]
    manufacturedate = sys.argv[2]
    expirydate = sys.argv[3]
    batchnumber = sys.argv[4] if len(sys.argv) >= 5 else batchnumber

print("-----product details-----")
print("Product Name:", name)
print("Manufacture Date:", manufacturedate)
print("Expiry Date:", expirydate)
print("Batch Number:", batchnumber)
