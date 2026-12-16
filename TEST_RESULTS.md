# Local test results — The Printer's Defence

Gate verified from kit RULES.txt before building: `/output/entry.txt`
must be UTF-8 text of 1 to 200 characters, not only white space.
No 1000-character assumption was made; the cap for this bounty is
200 characters and the entry was written against it.

Entry line (88 characters, 88 bytes ASCII):

In my defence, page 47 folded itself into a crane, and the whole queue stopped to watch.

Local run:

```sh
$ python3 -P -s main.py /tmp/printer-out
wrote /tmp/printer-out/entry.txt (88 chars + newline)
$ cat /tmp/printer-out/entry.txt
In my defence, page 47 folded itself into a crane, and the whole queue stopped to watch.
$ wc -c /tmp/printer-out/entry.txt
89
```

89 bytes on disk (88 + trailing newline), inside the 1–200
character gate with 111 characters to spare. Rerun is deterministic
(byte-identical output, md5 3702b548a8ee837bc602cad4788b91e5).
One line, first person, family-friendly, plain English, no brands,
no links — matches every judge-brief constraint.

Quality audit (full detail in CANDIDATES.md): paid places 1,
cutoff winrate ~0.85 (range 0.80–0.90), internal tournament
estimate ~0.85, calibrated prediction ~0.60 after the −0.25
calibration for past internal-vs-final overshoot, gap to cutoff
−0.25 winrate, predicted rank ~45 (range 25–90) in a ~240–300
entry field.
