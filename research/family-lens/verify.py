from fractions import Fraction as F
import json
assert F(5,2)**8>1001  # e>5/2 implies ln1001<8
assert 2<F(5,2)<3
assert F(5,2)**2>3    # ln3<2
n_delta=10000
raw=F(3)-F(9*n_delta,8*32)+F(8,32)
trade=F(3)-F(7*n_delta,8*32)+F(2,32)
assert raw < -348 and trade < -270
# exact ratio inequality: intersection/inner <= 1-7delta/4
for k in range(1,101):
    delta=F(1,10000*k*k)
    assert (1-F(9,4)*delta)/(1-delta/2)<=1-F(7,4)*delta
print(json.dumps({"source_delta_n":n_delta,"raw_exponent_per_m_upper":str(raw),
 "arbitrary_draw_tradeoff_exponent_per_m_upper":str(trade),"ratio_controls":100,
 "scope":"random family-only alignment obstruction; no universal h lower"},indent=2))
