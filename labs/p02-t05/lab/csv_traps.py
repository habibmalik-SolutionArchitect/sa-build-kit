"""CSV: splitting by hand against the csv module, and an identifier that loses its zeros."""
import csv, io

text = open("partner.csv", encoding="utf-8", newline="").read()
print("lines in file      :", len(text.splitlines()))
first = text.splitlines()[1]
print("split(',') fields  :", first.split(","))
rows = list(csv.DictReader(io.StringIO(text, newline="")))
print("csv module rows    :", len(rows))
print("address            :", rows[0]["address"])
print("note               :", repr(rows[1]["note"]))
as_int = int(rows[0]["partner_account"])
print("as int             :", as_int, "->", str(as_int) == rows[0]["partner_account"], "match")
print("as text, our form  :", rows[0]["partner_account"].lstrip("0"), "| zero-padded:", "40012345".zfill(10))
out = io.StringIO()
w = csv.writer(out, lineterminator="\n")
w.writerow(["40012345", "Flat 2, Mill Lane", 'Gate code "4471"\nside door', "=1+1"])
print("csv.writer output  :")
print(out.getvalue(), end="")
