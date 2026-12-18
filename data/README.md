# Data provenance

The two source tables (Customers and Transactions) were copied from the take-home
PDF, `DA Intern_Assignment.pdf`, and split into `customers.csv` and
`transactions.csv`. The Part 2 rule table is in `rules.csv`.

All times in `transactions.csv` are stored as Vietnam time (GMT+7), exactly as
the assignment records them, regardless of where the transaction happened.
Amounts are in VND.

The PDF table wraps long values across two visual lines. Values were
reconstructed from the PDF text spans and checked against the rendered pages.
Two values are intentionally left as printed because they are data-quality
findings:

- Transaction 7 latitude is `-92.253425`, outside the valid latitude range.
- Transaction 9 IP address is `156.33.341.9`, whose fourth octet is `341`
  (greater than 255); it is not a valid IPv4 address.

Transaction 7 longitude is printed as `-12.56842` followed by `20`; the
concatenated value is stored as `-12.5684220`. The extra trailing zero does not
change its numeric value.

Transaction 1 latitude/longitude are printed as `10.772109` + `5` and
`106.69827` + `84`; the reconstructed values are `10.7721095` and
`106.6982784`.

These are source values, not transcription choices: the analysis reports them
as data-quality issues rather than silently correcting them.
