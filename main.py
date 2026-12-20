import re,glob
print(sum(map(int,re.findall(r'took=(\d+)ms',open(f:=glob.glob('/input/*')[0]).read()))),file=open('/output/'+f[7:-2]+'out','w'))