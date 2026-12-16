import onnxruntime as ort,numpy as np,cv2,sys,time
S={}
def up(img,model,tile=160,pad=14):
    """img: BGR uint8. Returns a BGR float image 0..255, 4 times as large."""
    if model not in S:
        o=ort.SessionOptions(); o.intra_op_num_threads=2; S[model]=ort.InferenceSession(model+'.onnx',o,providers=['CPUExecutionProvider'])
    s=S[model]; h,w=img.shape[:2]; x=cv2.copyMakeBorder(img,pad,pad,pad,pad,cv2.BORDER_REFLECT_101)[:,:,::-1].astype(np.float32)/255; out=np.zeros((h*4,w*4,3),np.float32)
    for y in range(0,h,tile):
        for X in range(0,w,tile):
            th,tw=min(tile,h-y),min(tile,w-X); t=x[y:y+th+2*pad,X:X+tw+2*pad].transpose(2,0,1)[None]; r=s.run(None,{'data':np.ascontiguousarray(t)})[0][0].transpose(1,2,0); out[y*4:(y+th)*4,X*4:(X+tw)*4]=r[pad*4:(pad+th)*4,pad*4:(pad+tw)*4]
    return np.clip(out[:,:,::-1]*255,0,255)
if __name__=='__main__':
    im=cv2.imread(sys.argv[1]); 
    for m in sys.argv[3:]: t=time.time(); cv2.imwrite(f'{sys.argv[2]}_{m}.png',up(im,m)); print(m,round(time.time()-t,1),'s')
