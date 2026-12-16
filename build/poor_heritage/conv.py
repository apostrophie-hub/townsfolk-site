"""ncnn RRDB model to ONNX, written by hand so that no extra package is needed."""
import sys,struct,numpy as np
def vi(n):
    o=b''
    n&=(1<<64)-1
    while True:
        b=n&127; n>>=7
        if n: o+=bytes([b|128])
        else: return o+bytes([b])
def ld(f,b): return vi(f<<3|2)+vi(len(b))+b
def iv(f,n): return vi(f<<3)+vi(n)
def st(f,s): return ld(f,s.encode())
def tensor(name,a):
    t={np.dtype('float32'):1,np.dtype('int64'):7}[a.dtype]
    return b''.join(iv(1,d) for d in a.shape)+iv(2,t)+st(8,name)+ld(9,a.tobytes())
def attr(n,v):
    if isinstance(v,float): return st(1,n)+vi(2<<3|5)+struct.pack('<f',v)+iv(20,1)
    if isinstance(v,int): return st(1,n)+iv(3,v)+iv(20,2)
    if isinstance(v,str): return st(1,n)+ld(4,v.encode())+iv(20,3)
    return st(1,n)+b''.join(iv(8,x) for x in v)+iv(20,7)
def node(op,i,o,**k): return b''.join(st(1,x) for x in i)+b''.join(st(2,x) for x in o)+st(4,op)+b''.join(ld(5,attr(a,v)) for a,v in k.items())
def vinfo(n): 
    dims=ld(1,iv(1,1))+ld(1,iv(1,3))+ld(1,st(2,'h'+n))+ld(1,st(2,'w'+n)); return st(1,n)+ld(2,ld(1,iv(1,1)+ld(2,dims)))
def go(src,dst):
    L=open(src+'.param').read().split('\n')[2:]; B=open(src+'.bin','rb').read(); p=0; N=[];W=[]; last=None
    def w(n,a): W.append(tensor(n,a)); return n
    w('sc',np.array([1,1,2,2],np.float32)); consts={}
    def c(v):
        n='c%g'%v
        if n not in consts: consts[n]=w(n,np.array(v,np.float32))
        return n
    for l in L:
        f=l.split()
        if not f: continue
        op,name,ni,no=f[0],f[1],int(f[2]),int(f[3]); I=f[4:4+ni]; O=f[4+ni:4+ni+no]; P=dict(x.split('=') for x in f[4+ni+no:])
        if op=='Input': continue
        if op=='Split':
            for o in O: N.append(node('Identity',I,[o]))
        elif op=='Concat': N.append(node('Concat',I,O,axis=1))
        elif op=='ReLU': N.append(node('LeakyRelu',I,O,alpha=float(P.get('0',0))))
        elif op=='Interp': N.append(node('Resize',[I[0],'','sc'],O,mode='nearest',coordinate_transformation_mode='asymmetric',nearest_mode='floor'))
        elif op=='Convolution':
            out=int(P['0']);k=int(P['1']);n=int(P['6']); tag=struct.unpack_from('<I',B,p)[0]; p+=4
            if tag==0x01306B47: a=np.frombuffer(B,np.float16,n,p).astype(np.float32); p+=(n*2+3)//4*4
            elif tag==0: a=np.frombuffer(B,np.float32,n,p).copy(); p+=n*4
            else: raise SystemExit('tag %x'%tag)
            a=a.reshape(out,n//(out*k*k),k,k); b=np.frombuffer(B,np.float32,out,p).copy(); p+=out*4
            act=P.get('9'); o=O[0]+'_r' if act=='2' else O[0]
            N.append(node('Conv',[I[0],w(name+'w',a),w(name+'b',b)],[o],kernel_shape=[k,k],pads=[k//2]*4,strides=[1,1]))
            if act=='2': N.append(node('LeakyRelu',[o],O,alpha=float(P['-23310'].split(',')[1])))
        elif op=='Eltwise':
            co=P.get('-23301'); X=I
            if co:
                co=[float(x) for x in co.split(',')[1:]]; X=[]
                for i,k in zip(I,co):
                    if k==1: X.append(i)
                    else: N.append(node('Mul',[i,c(k)],[i+'_m'+name])); X.append(i+'_m'+name)
            N.append(node('Add',X,O))
        elif op=='BinaryOp':
            t={'0':'Add','1':'Sub','2':'Mul'}[P.get('0','0')]
            N.append(node(t,[I[0],c(float(P['2']))] if P.get('1')=='1' else I,O))
        elif op=='PReLU': raise SystemExit('prelu')
        else: raise SystemExit(op)
        last=O[0]
    assert p==len(B),(p,len(B))
    g=b''.join(ld(1,n) for n in N)+st(2,'g')+b''.join(ld(5,x) for x in W)+ld(11,vinfo('data'))+ld(12,vinfo(last))
    open(dst,'wb').write(iv(1,8)+ld(8,iv(2,13))+ld(7,g)); print(dst,last)
for m in sys.argv[1:]: go('/home/claude/upscayl/upscayl/resources/models/'+m,m+'.onnx')
