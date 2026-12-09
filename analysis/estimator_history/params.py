# Frozen parameter sets (final FIPS 203 / FIPS 204 values).  Shared by run_new.py / run_old.py.
# Key-recovery MLWE instances, treated as plain LWE (module structure ignored), as in
# lattice-estimator's schemes.py and the Kyber/Dilithium specs.
#   name, n (=l*256 secret coeffs), q, secret/error distribution kind, eta, m (=k*256 samples)
#   "cb"  = centered binomial with parameter eta (variance eta/2)   -- ML-KEM
#   "u"   = uniform on [-eta, eta] (variance ((2eta+1)^2-1)/12)     -- ML-DSA
PARAMS = [
    ("Kyber512",   2*256, 3329,    "cb", 3, 2*256),   # ML-KEM-512:  k=2, eta1=3
    ("Kyber768",   3*256, 3329,    "cb", 2, 3*256),   # ML-KEM-768:  k=3, eta1=2
    ("Kyber1024",  4*256, 3329,    "cb", 2, 4*256),   # ML-KEM-1024: k=4, eta1=2
    ("Dilithium2", 4*256, 8380417, "u",  2, 4*256),   # ML-DSA-44: (k,l)=(4,4), eta=2
    ("Dilithium3", 5*256, 8380417, "u",  4, 6*256),   # ML-DSA-65: (k,l)=(6,5), eta=4
    ("Dilithium5", 7*256, 8380417, "u",  2, 8*256),   # ML-DSA-87: (k,l)=(8,7), eta=2
]
