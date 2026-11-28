/* The inner loop of organic/vocal_tube.py: travelling waves in a tube of N sections with a side branch (the nose).
   One call runs `steps` steps with the tube's shape moving in a straight line from d0 to d1 (diameters; area = d*d).
   After the design of the Kelly-Lochbaum tube as it is run in N. Thapen's Pink Trombone (MIT licence): scattering at
   every junction by the two areas, a three-way junction where the nose leaves, reflection at the glottis and at the
   lips. Written anew here. */
#include <math.h>

static float refl(float a, float b) { float s = a + b; return s < 1e-9f ? 0.999f : (a - b) / s; }

void tube_run(int steps, const float *glot, const float *noise, int N, const float *d0, const float *d1,
              int M, const float *nd, float v0, float v1, int ns, float *R, float *L, float *nR, float *nL,
              float glot_refl, float lip_refl, float fade, float thin, float turb, float *flow, float *out,
              float soft, float *lips_lp, float *nose_lp)
{
    float jR[64], jL[64], njR[32], njL[32];
    for (int s = 0; s < steps; s++) {
        float t = (float)(s + 1) / (float)steps;
        float A[64];
        int k = 0;                                   /* the narrowest open place: where the air hisses */
        float dk = 1e9f;
        for (int i = 0; i < N; i++) {
            float d = d0[i] + t * (d1[i] - d0[i]);
            if (d < 0) d = 0;
            A[i] = d * d;
            if (i > 1 && d > 0 && d < dk) { dk = d; k = i; }
        }
        float v = v0 + t * (v1 - v0);
        float Av = v * v;
        jR[0] = L[0] * glot_refl + glot[s];
        /* at the open end the high notes leave and the low ones turn back: what is reflected is the wave smoothed
           (`soft`: how much of each step's change it follows), so the high resonances are damped as in a mouth */
        *lips_lp += soft * (R[N - 1] - *lips_lp);
        jL[N] = *lips_lp * lip_refl;
        for (int i = 1; i < N; i++) {
            float r = refl(A[i - 1], A[i]);
            float w = r * (R[i - 1] + L[i]);
            jR[i] = R[i - 1] - w;
            jL[i] = L[i] + w;
        }
        {   /* where the nose leaves: three tubes meet */
            float sum = A[ns - 1] + A[ns] + Av;
            if (sum < 1e-9f) sum = 1e-9f;
            float rl = (2 * A[ns - 1] - sum) / sum, rr = (2 * A[ns] - sum) / sum, rn = (2 * Av - sum) / sum;
            jL[ns] = rl * R[ns - 1] + (1 + rl) * (nL[0] + L[ns]);
            jR[ns] = rr * L[ns] + (1 + rr) * (R[ns - 1] + nL[0]);
            njR[0] = rn * nL[0] + (1 + rn) * (L[ns] + R[ns - 1]);
        }
        /* air forced through a narrow place makes noise there, in step with how much air is moving */
        /* (how much air: what the glottis lets through, smoothed; not the wave at the narrow place, which holds the
           noise itself: that fed on itself and the tube blew up, found 2026-11-28 16:19) */
        *flow += 0.01f * (fabsf(glot[s]) - *flow);
        if (dk < thin) {
            float n = turb * noise[s] * (1 - dk / thin) * (*flow);
            jR[k] += n; jL[k] += n;
        }
        for (int i = 0; i < N; i++) {
            R[i] = jR[i] * fade; L[i] = jL[i + 1] * fade;
            if (!(R[i] > -50.0f && R[i] < 50.0f)) R[i] = 0;   /* a wave never grows without bound; nor may a fault */
            if (!(L[i] > -50.0f && L[i] < 50.0f)) L[i] = 0;
        }
        float lips = R[N - 1] * (A[N - 1] > 0 ? 1.0f : 0.0f);
        *nose_lp += soft * (nR[M - 1] - *nose_lp);
        njL[M] = *nose_lp * lip_refl;
        for (int i = 1; i < M; i++) {
            float r = refl(nd[i - 1] * nd[i - 1], nd[i] * nd[i]);
            float w = r * (nR[i - 1] + nL[i]);
            njR[i] = nR[i - 1] - w;
            njL[i] = nL[i] + w;
        }
        for (int i = 0; i < M; i++) {
            nR[i] = njR[i] * fade; nL[i] = njL[i + 1] * fade;
            if (!(nR[i] > -50.0f && nR[i] < 50.0f)) nR[i] = 0;
            if (!(nL[i] > -50.0f && nL[i] < 50.0f)) nL[i] = 0;
        }
        out[s] = lips + nR[M - 1] * (Av > 1e-6f ? 1.0f : 0.0f);
    }
}
