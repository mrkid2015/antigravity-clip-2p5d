#pragma once
// Physics only where real physics is needed: falling, bouncing, rolling,
// stacking props. Main character stays kinematic/timeline-driven.
// Handover keyframe -> physics at contact frame, back when settled.
// Backend: Rapier (C binding) or Box2D. Fixed timestep, substeps vs tunneling.
struct PhysicsWorld { void step(double dt); };
