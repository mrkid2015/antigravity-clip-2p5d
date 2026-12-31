#include "timeline.h"
#include <cmath>
#include <cstdio>
#include <fstream>
#include <regex>
#include <sstream>
// Minimal timeline.json parser: fps, duration_s, cue points.
// Swap for nlohmann/json when the engine grows.
static double grab(const std::string& s, const char* key, double fallback){
  std::regex re(std::string("\"")+key+"\"\\s*:\\s*([0-9.]+)");
  std::smatch m; return std::regex_search(s,m,re) ? std::stod(m[1]) : fallback;
}
Timeline load_timeline(const std::string& path){
  std::ifstream in(path); std::stringstream ss; ss<<in.rdbuf();
  std::string s=ss.str(); Timeline tl;
  tl.fps=grab(s,"fps",25); tl.duration_s=grab(s,"duration_s",0);
  std::regex cue("\"beat_id\"\\s*:\\s*\"([^\"]+)\"[^}]*\"start_s\"\\s*:\\s*([0-9.]+)[^}]*\"hit_point_s\"\\s*:\\s*([0-9.]+)[^}]*\"duration_s\"\\s*:\\s*([0-9.]+)");
  for(auto it=std::sregex_iterator(s.begin(),s.end(),cue); it!=std::sregex_iterator(); ++it){
    auto m=*it; tl.cues.push_back({m[1],std::stod(m[2]),std::stod(m[3]),std::stod(m[4])});
  }
  return tl;
}
double ease_in_out(double t){ return t<.5 ? 4*t*t*t : 1-std::pow(-2*t+2,3)/2; }
double ease_out(double t){ return 1-std::pow(1-t,3); }
double ease_in(double t){ return t*t*t; }
