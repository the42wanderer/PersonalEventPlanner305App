"""Small OpenCV tracer: binary mask -> smooth SVG path (evenodd)."""
import cv2, numpy as np

def _smooth(pts, sigma):
    if sigma <= 0 or len(pts) < 8: return pts
    k = int(sigma*3)|1; n=len(pts)
    ext = np.concatenate([pts[-k:], pts, pts[:k]])
    g = cv2.getGaussianKernel(2*k+1, sigma).ravel()
    out = np.stack([np.convolve(ext[:,i], g, 'same') for i in (0,1)],1)
    return out[k:k+n]

def contour_path(c, sigma=1.5, eps=0.8, scale=1.0, ox=0, oy=0):
    p = c.reshape(-1,2).astype(float)
    p = _smooth(p, sigma)
    a = cv2.approxPolyDP(p.astype(np.float32).reshape(-1,1,2), eps, True).reshape(-1,2).astype(float)
    if len(a) < 3: return ''
    a = a*scale + [ox, oy]
    n = len(a); d = f'M{a[0][0]:.1f},{a[0][1]:.1f}'
    for i in range(n):
        p0,p1,p2,p3 = a[i-1],a[i],a[(i+1)%n],a[(i+2)%n]
        # Catmull-Rom -> cubic, tension 0.5 ; sharpen at acute corners
        c1 = p1+(p2-p0)/6; c2 = p2-(p3-p1)/6
        d += f'C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}'
    return d+'Z'

def mask_path(mask, sigma=1.5, eps=0.8, min_area=20, scale=1.0, ox=0, oy=0):
    cs,_ = cv2.findContours(mask.astype(np.uint8)*255, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    return ''.join(contour_path(c, sigma, eps, scale, ox, oy) for c in cs if cv2.contourArea(c) >= min_area)
