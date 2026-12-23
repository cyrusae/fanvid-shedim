from . import act1 as A
try: from . import act2 as B
except ImportError: B = None
T = [(0, A.intro), (14.35, A.outside), (29.25, A.ashes), (36.45, A.parade), (50.8, A.patter), (66.92, A.plates), (72.8, A.terms), (83.95, A.gone), (86.55, A.darkroom), (94.35, A.reveal), (102.25, A.sheydim), (109.75, A.canon), (119.9, A.bowl)]
if B: T += B.T
END = 237.48
def frame(e, t):
    f = [q for a, q in T if a <= t + 1e-6][-1]; return f(e, t)
def cuts(): return [a for a, _ in T]
