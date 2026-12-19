/* softmax_c.c - plain float softmax in C on one DeiT-Tiny layer (591 rows x L = 197).
 * A hand-written software baseline next to the golden model (bench_ref.py).
 * Three passes per row (max, exp + sum, scale), one thread, best of 200 runs.
 * The core clock is estimated with a dependent add chain (x86-64 only) to turn time into cycles.
 *
 * Build and run (from the repo root):
 *   gcc -O2 -o /tmp/softmax_c sw/bench/softmax_c.c -lm && /tmp/softmax_c
 *   gcc -O3 -march=native -ffast-math -o /tmp/softmax_c_vec sw/bench/softmax_c.c -lm && /tmp/softmax_c_vec
 */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

#define L 197
#define R 591

static float x[R][L], y[R][L];

static double now_s(void)
{
  struct timespec t;
  clock_gettime(CLOCK_MONOTONIC, &t);
  return t.tv_sec + t.tv_nsec * 1e-9;
}

/* 4 dependent adds per iteration, about 4 core cycles per iteration */
static double core_ghz(void)
{
  long n = 400000000, a = 0;
  double t0 = now_s();
  __asm__ volatile("1: add $1,%0\n add $1,%0\n add $1,%0\n add $1,%0\n dec %1\n jnz 1b"
                   : "+r"(a), "+r"(n));
  return 4.0 * 400000000 / (now_s() - t0) / 1e9;
}

static void softmax_row(const float *a, float *o)
{
  float m = a[0];
  for (int i = 1; i < L; i++)
    if (a[i] > m) m = a[i];
  float s = 0;
  for (int i = 0; i < L; i++) {
    o[i] = expf(a[i] - m);
    s += o[i];
  }
  float r = 1.0f / s;
  for (int i = 0; i < L; i++) o[i] *= r;
}

int main(void)
{
  srand(1);
  for (int r = 0; r < R; r++)
    for (int i = 0; i < L; i++) x[r][i] = (rand() % 256 - 128) * 0.0625f;

  double best = 1e9;
  volatile float sink = 0;
  for (int it = 0; it < 200; it++) {
    double t0 = now_s();
    for (int r = 0; r < R; r++) softmax_row(x[r], y[r]);
    double d = now_s() - t0;
    if (d < best) best = d;
    sink += y[3][5];
  }
  double ghz = core_ghz();
  printf("layer (%d rows x L=%d): %.1f us, per row %.0f ns, core ~%.2f GHz -> ~%.0f cycles/row\n",
         R, L, best * 1e6, best / R * 1e9, ghz, best / R * ghz * 1e9);
  return 0;
}
