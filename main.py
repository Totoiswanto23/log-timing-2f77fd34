import glob,re
n,=glob.glob('/input/*')
print(sum(map(int,re.findall('took=(\\d+)ms',open(n).read()))),file=open('/output/'+n[7:-2]+'out','w'))