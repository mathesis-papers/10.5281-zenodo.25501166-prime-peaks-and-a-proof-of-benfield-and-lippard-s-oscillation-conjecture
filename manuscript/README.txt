Prime peaks and a proof of Benfield and Lippard's oscillation conjecture

Build with tectonic note.tex (Tectonic 0.17.0) or run pdflatex note.tex twice.
The bibliography is embedded. For the dated build use SOURCE_DATE_EPOCH=1797724800.

Run python3 verify.py with Python 3.9 or later. Compare with checker-output.txt.
The script checks exact integer bounds for primes from 7 to 499. It reproduces
the six small cases in Section 3. The last line checks the weaker comparison
(3/2)^p/(2p) for primes from 193 to 499. The general height and ratio estimates
are proved in the text. The Lean links cover the stated stabilization and
oscillation results and the supporting inequalities.

CC BY 4.0. Haobo Ma and Wenlin Zhang, 2026.
