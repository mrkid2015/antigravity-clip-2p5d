#include "timeline.h"
#include "renderer.h"
#include <cstdio>
// Usage: clip_engine timeline.json frames_dir
// Renders deterministic frame sequence at timeline fps; mux audio with ffmpeg after.
int main(int argc,char**argv){
  if(argc<3){ std::printf("usage: clip_engine timeline.json frames_dir\n"); return 1; }
  Timeline tl=load_timeline(argv[1]);
  Renderer r; r.init(1920,1080);
  int frames=(int)(tl.duration_s*tl.fps);
  for(int i=0;i<frames;i++){
    char path[512]; std::snprintf(path,sizeof path,"%s/%05d.png",argv[2],i);
    r.render_frame(tl,i/tl.fps,path);
  }
  std::printf("rendered %d frames\n",frames);
  return 0;
}
