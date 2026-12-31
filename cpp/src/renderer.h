#pragma once
#include "timeline.h"
// 2.5D renderer: cut-out puppet billboards in low-poly 3D environment.
// Layers back-to-front: sky, far env, mid env, ground, contact shadow,
// set dressing, crowd, supporting, main rig, held props, foreground DOF,
// effects, graphic inserts, PiP, typography, grading/vignette.
// Camera rig: target + eased keyframes, one movement per shot,
// hit point at end of easing curve. Deterministic offline frame capture.
struct Renderer { bool init(int w,int h); void render_frame(const Timeline&, double time_s, const char* out_png); };
