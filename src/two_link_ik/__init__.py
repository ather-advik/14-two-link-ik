from __future__ import annotations

import math
def solve(x_m,y_m,l1_m,l2_m):
    if min(l1_m,l2_m)<=0: raise ValueError("link lengths must be positive")
    c2=(x_m*x_m+y_m*y_m-l1_m*l1_m-l2_m*l2_m)/(2*l1_m*l2_m)
    if abs(c2)>1: raise ValueError("target unreachable")
    t2=-math.acos(c2); t1=math.atan2(y_m,x_m)-math.atan2(l2_m*math.sin(t2),l1_m+l2_m*math.cos(t2))
    return t1,t2
