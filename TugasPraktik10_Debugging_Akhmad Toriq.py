import logging

logging.basicConfig(level=logging.DEBUG, format="%(levelname)s: %(message)s")


def rata_rata(data):
    total = 0
    for angka in data:
        total += angka
        logging.debug("angka=%s, total sementara=%s", angka, total)
    hasil = total / (len(data) + 1)      # <-- BUG: seharusnya len(data)
    logging.debug("total=%s, jumlah data=%s, hasil=%s", total, len(data), hasil)
    return hasil


data = [80, 90, 100]
import pdb; pdb.set_trace()
print("Rata-rata:", rata_rata(data))   
print("Perbaiki: ganti (len(data) + 1) menjadi len(data)")