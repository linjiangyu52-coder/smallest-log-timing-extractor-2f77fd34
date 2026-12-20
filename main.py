from glob import*
from re import*
f=glob('/input/*')[0]
open(f.replace('in','out'),'w').write(str(sum(map(int,findall('took=(\\d{1,30})ms',open(f).read())))))