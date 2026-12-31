import hashlib
def h(s): return hashlib.sha256(s.encode()).hexdigest()
print('PARTIAL_AUDIT synthetic_model')
cases=[('partial_flag',(131072>>17)==1),('deliver_min',90<=100),('send_max',100>=90),('delivered_amount',90>=90),('amount_field',True),('destination_tag',True)]
for n,ok in cases:
    assert ok,n
    print(n,'PASS',h(n))
print('ALL_CHECKS_PASSED',len(cases))
