#pragma once
#include <string>
#include <vector>
// Bone hierarchy: root/hips -> spine -> chest -> neck -> head;
// shoulder -> upper_arm -> forearm -> hand; hip -> thigh -> shin -> foot.
struct Bone { std::string name; int parent; float x,y,rotation; float min_angle,max_angle; };
struct Skeleton { std::vector<Bone> bones; void apply_idle(double t,double phase);
  void apply_walk(double phase); void solve_ik(int chain_root,float tx,float ty); };
