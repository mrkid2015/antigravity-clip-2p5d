#pragma once
#include <string>
#include <vector>
struct CuePoint { std::string beat_id; double start_s; double hit_point_s; double duration_s; };
struct Timeline { double fps = 25; double duration_s = 0; std::vector<CuePoint> cues; };
Timeline load_timeline(const std::string& path);
double ease_in_out(double t); double ease_out(double t); double ease_in(double t);
