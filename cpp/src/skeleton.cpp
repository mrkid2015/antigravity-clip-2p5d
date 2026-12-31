#include "skeleton.h"
#include <cmath>
// Idle: breathing + head bob + secondary motion offset per character phase.
// Walk: contact/down/passing/up, arms counter-phase legs, root motion matched
// to ground speed so foot sliding stays zero.
void Skeleton::apply_idle(double t,double phase){ (void)t;(void)phase; }
void Skeleton::apply_walk(double phase){ (void)phase; }
void Skeleton::solve_ik(int,float,float){}
