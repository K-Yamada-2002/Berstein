# Two strict enlargements of the 8-local joint envelope, at its exact cap

Starting from Y8 (the 13-ban joint envelope of Y6 and old S8), safe reversal-symmetric excursions were added and then encoded as 8-local SFTs. These are actual-language inclusions, not merely deletion/addition of syntactically redundant bans.

|language|bans|bi-extendible length-8 words|exact height cap|
|---|---:|---:|---|
|Y8|13|5590|(80−√10)/18|
|E21|21|5604|(80−√10)/18|
|E22|22|5608|(80−√10)/18|

E21 contains the actual word 11312212 not in Y8; E22 contains 11312213 not in E21. Both make the old forbidden subword 13122 legal in controlled contexts. The exact banned words appear in the JSON inputs. The entire cap assertion is replayed on independent raw de Bruijn graphs, enumerating and pruning literal length-8 words, then outward-rounded integer dynamic programming at every central 3 edge. For E21 there are 1888 strict upper inequalities and one exact periodic tie; E22 has 1889 strict and one tie. At digits 1 and 2 the universal Perron height is <4. The periodic tie equals the original exact cap. This proves strict safe enlargements but no interval inclusion, and does not assert maximality of E22.

Run in this directory:
```
python audit_extra.py 8 union8-safe.json extra-multi-2-8.json extra-multi-3-8.json > replay.json
cmp replay.json extra-audit.json
sha256sum -c SHA256SUMS
```
