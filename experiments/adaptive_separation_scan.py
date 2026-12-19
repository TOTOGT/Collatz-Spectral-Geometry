"""Scan small (q,r,L) for configurations where the best FIXED resolved partition fails but the ADAPTIVE (per-level) choice passes.
Decisions by integer enclosures. Prints one line per configuration."""
import sys
from adaptive_partition_check import analyse
qq,rr=int(sys.argv[1]),int(sys.argv[2]); Ls=[int(x) for x in sys.argv[3:]]
configs=[(qq,rr,L) for L in Ls]
for q,r,L in configs:
    try: o,_=analyse(q,r,L)
    except AssertionError as e: print("skip",(q,r,L),e); continue
    tag="SEPARATES-FIXED" if (o['ad_pass'] and not o['res_pass']) else ("res-beats-agg" if (o['res_pass'] and not o['agg_pass']) else "")
    print("(q,r,L)=%s agg %.4f res %.4f ad %.4f  pass agg/res/ad = %s/%s/%s %s"%((q,r,L),o['agg'],o['res'],o['ad'],o['agg_pass'],o['res_pass'],o['ad_pass'],tag),flush=True)
