_a,_b=int((LS[9]-.05)*SR),int((LS[10]-.02)*SR); _s=bp(v[_a:_b],420,3200); _s=np.tanh(_s*3.2)*.42; _n=np.zeros(N); _n[_a:_b]=_s
for _d,_g in ((.085,.30),(.17,.16),(.27,.09)): _k=int(_d*SR); _n[_k:]+=np.concatenate([np.zeros(_a),_s,np.zeros(N-_b)])[:-_k]*_g
v[_a:_b]=0; v+=_n*1.15
