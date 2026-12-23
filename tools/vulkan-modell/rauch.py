"""Aschewolke als räumliche Strömung berechnen (Auftrieb, Wirbel, Wind) und mit Sonnenlicht und Selbstschatten zeichnen.
Aufruf: python3 rauch.py ZIEL.webp   -> Bogen mit 6 x 6 Bildern und Durchsicht"""
import sys, math, numpy as np
from numba import njit, prange
from scipy.fft import dctn, idctn
from scipy.ndimage import gaussian_filter, zoom
from PIL import Image
NX, NY, NZ, ZS = 144, 96, 232, 196; VX, VZ = 52, 5                    # Raster und Ort des Schlots
SCHRITTE, BILDER = 180, 36; rng = np.random.default_rng(2)
@njit(inline="always")
def tri(A, x, y, z):
    x = min(max(x, 0.), NX - 1.001); y = min(max(y, 0.), NY - 1.001); z = min(max(z, 0.), NZ - 1.001); i, j, k = int(x), int(y), int(z); a, b, c = x - i, y - j, z - k
    return (((A[i,j,k]*(1-c)+A[i,j,k+1]*c)*(1-b)+(A[i,j+1,k]*(1-c)+A[i,j+1,k+1]*c)*b)*(1-a)+((A[i+1,j,k]*(1-c)+A[i+1,j,k+1]*c)*(1-b)+(A[i+1,j+1,k]*(1-c)+A[i+1,j+1,k+1]*c)*b)*a)
@njit(parallel=True)
def weiter(A, U, V, W, dt, rauch):                                  # MacCormack: hält feine Ballen scharf
    B = np.empty_like(A); C = np.empty_like(A)
    for i in prange(NX):
        for j in range(NY):
            for k in range(NZ):
                x, y, z = i-dt*U[i,j,k], j-dt*V[i,j,k], k-dt*W[i,j,k]; B[i,j,k] = 0. if rauch and (x < 0 or y < 0 or z < 0 or x > NX-1 or y > NY-1 or z > NZ-1) else tri(A, x, y, z)
    for i in prange(NX):
        for j in range(NY):
            for k in range(NZ):
                x, y, z = i-dt*U[i,j,k], j-dt*V[i,j,k], k-dt*W[i,j,k]; r = tri(B, i+dt*U[i,j,k], j+dt*V[i,j,k], k+dt*W[i,j,k]); v = B[i,j,k]+.5*(A[i,j,k]-r)
                a, b, c = min(max(int(x),0),NX-2), min(max(int(y),0),NY-2), min(max(int(z),0),NZ-2); q = A[a:a+2,b:b+2,c:c+2]; lo, hi = q.min(), q.max(); C[i,j,k] = min(max(v, lo), hi) if B[i,j,k] != 0. else 0.
    return C
kx, ky, kz = [2 - 2 * np.cos(np.pi * np.arange(n) / n) for n in (NX, NY, NZ)]; EIG = kx[:, None, None] + ky[None, :, None] + kz[None, None, :]; EIG[0, 0, 0] = 1
def druck(U, V, W):
    d = np.zeros_like(U); d[1:] += U[1:] - U[:-1]; d[:, 1:] += V[:, 1:] - V[:, :-1]; d[:, :, 1:] += W[:, :, 1:] - W[:, :, :-1]
    p = dctn(d, type=2, workers=4); p /= -EIG; p[0, 0, 0] = 0; p = idctn(p, type=2, workers=4).astype(np.float32)
    U[:-1] -= p[1:] - p[:-1]; V[:, :-1] -= p[:, 1:] - p[:, :-1]; W[:, :, :-1] -= p[:, :, 1:] - p[:, :, :-1]; return U, V, W
def wirbel(U, V, W, e):
    g = lambda A: np.gradient(A); Ux, Uy, Uz = g(U); Vx, Vy, Vz = g(V); Wx, Wy, Wz = g(W); a, b, c = Wy - Vz, Uz - Wx, Vx - Uy; m = np.sqrt(a*a+b*b+c*c); nx, ny, nz = g(m); l = np.sqrt(nx*nx+ny*ny+nz*nz) + 1e-4; nx /= l; ny /= l; nz /= l
    return e*(ny*c-nz*b), e*(nz*a-nx*c), e*(nx*b-ny*a)
@njit(parallel=True)
def licht(D, sx, sy, dichte):                                 # Sonne von links oben vorn: Schatten schichtweise nach unten tragen
    L = np.ones_like(D)
    for k in range(NZ - 2, -1, -1):
        for i in prange(NX):
            for j in range(NY):
                x, y = i + sx, j + sy
                if x < 0 or y < 0 or x > NX - 2 or y > NY - 2: L[i,j,k] = 1.; continue
                a, b = int(x), int(y); u, v = x - a, y - b; o = (L[a,b,k+1]*(1-v)+L[a,b+1,k+1]*v)*(1-u)+(L[a+1,b,k+1]*(1-v)+L[a+1,b+1,k+1]*v)*u; d = (D[a,b,k+1]*(1-v)+D[a,b+1,k+1]*v)*(1-u)+(D[a+1,b,k+1]*(1-v)+D[a+1,b+1,k+1]*v)*u
                L[i,j,k] = o * math.exp(-d * dichte)
    return L
@njit(parallel=True)
def bild(D, T, L, A, w, h, dichte):
    o = np.zeros((h, w, 4), np.float32)
    for y in prange(h):
        for x in range(w):
            X, Z = (x + .5) / w * NX - .5, (1 - (y + .5) / h) * ZS - .5; tr = 1.; r = g = b = 0.
            for q in range(NY * 2):
                Y = q * .5; d = tri(D, X, Y, Z)
                if d < .004: continue
                a = 1 - math.exp(-d * dichte * .5); s = tri(L, X, Y, Z); um = tri(A, X, Y, Z); he = tri(T, X, Y, Z); gl = max(0., he - .55) ** 1.5 * 2.2
                e = .20 + .30 * um + .78 * s; r += tr * a * (e * .66 + gl * 2.2); g += tr * a * (e * .635 + gl * .75); b += tr * a * (e * .61 + gl * .12); tr *= 1 - a
                if tr < .01: break
            al = 1 - tr
            if al > .003: o[y,x,0], o[y,x,1], o[y,x,2] = r/al, g/al, b/al
            o[y,x,3] = al
    return o
if __name__ == "__main__":
    U, V, W, D, T = [np.zeros((NX, NY, NZ), np.float32) for _ in range(5)]; x, y, z = np.ogrid[:NX, :NY, :NZ]; w, h = 360, int(360 * ZS / NX); aus = []; dt = 1.
    schlot = np.exp(-(((x - VX) ** 2 + (y - NY / 2) ** 2) / 5.2 ** 2) ** 2) * np.exp(-((z - VZ) / 3.) ** 2); schlot = schlot.astype(np.float32)
    for n in range(SCHRITTE):
        s = n / SCHRITTE; staerke = min(1, s / .03) * max(0, 1 - max(0, s - .50) / .14) * (1 + .35 * math.sin(n * .55) + .2 * math.sin(n * 1.31))
        if staerke > 0:
            ra = 1 + .8 * gaussian_filter(rng.normal(0, 1, (NX, NY, 12)), 1.6)[:, :, :1] * 3.; q = np.clip(schlot * staerke * ra, 0, 1.4); D = np.maximum(D, np.minimum(q, 1.) * 1.15).astype(np.float32); T = np.maximum(T, np.minimum(q, 1.)).astype(np.float32); W = np.maximum(W, q * 4.6); k = gaussian_filter(rng.normal(0, 1, U.shape[:2]), 2.) * 5; U += q * k[:, :, None] * .30; V += q * np.roll(k, 7, 0)[:, :, None] * .30
        a, b, c = wirbel(U, V, W, .13); wind = .010 * (z / NZ); U = U + a + wind * (D > .02); V = V + b; W = W + c + T * .17 + D * .02
        U, V, W = [v * .995 for v in (U, V, W)]; m = np.sqrt(U*U+V*V+W*W); m = np.minimum(1, 6.0 / np.maximum(m, 1e-6)); U, V, W = U*m, V*m, W*m; U, V, W = [gaussian_filter(v, .42) for v in (U, V, W)]; oben = np.clip((NZ - 4 - z) / 30., 0, 1); U, V = U * oben, V * oben
        U, V, W = druck(*[v.astype(np.float32) for v in (U, V, W)]); Ud = U + (.08 + .75 * z / NZ).astype(np.float32); f = [weiter(v, Ud, V, W, dt, i > 2) for i, v in enumerate((U, V, W, D, T))]; U, V, W, D, T = f; D *= .996 if s < .66 else .972; T *= .982
        if n % (SCHRITTE // BILDER) == SCHRITTE // BILDER - 1:
            L = licht(D, -.75, -.62, .30); A = np.exp(-gaussian_filter(D, 5) * 2.6).astype(np.float32); aus.append(bild(D, T, L, A, w, h, .55)); print(n, float(W.max()), float(D.sum()), flush=True)
    bogen = Image.new("RGBA", (w * 6, h * 6))
    for i, a in enumerate(aus[:36]):
        c = np.clip(a, 0, 1); c[..., :3] = c[..., :3] ** (1 / 1.5); bogen.paste(Image.fromarray((c * 255).astype(np.uint8), "RGBA"), (i % 6 * w, i // 6 * h))
    bogen.save(sys.argv[1], quality=72, alpha_quality=80, method=6); print(bogen.size)
