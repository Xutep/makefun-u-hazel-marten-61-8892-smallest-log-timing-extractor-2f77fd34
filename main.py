import glob,re
print(sum(map(int,re.findall('took=(\d+)ms',open(f:=glob.glob('/input/*')[0]).read()))),file=open('/output/'+f[7:-2]+'out','w'))