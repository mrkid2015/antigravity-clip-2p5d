#!/usr/bin/env python3
"""Mix voice + ducked music bed to target loudness with ffmpeg.
Usage: audio_mix.py voice.wav music.mp3 out.wav [music_db_below_voice]"""
import subprocess, sys
def main(voice,music,out,below=18):
    fc=(f"[1:a]volume=-{below}dB,aloop=loop=-1:size=2e9[m];"
        f"[0:a][m]sidechaincompress=threshold=0.02:ratio=8:attack=5:release=300[duck];"
        f"[0:a][duck]amix=inputs=2:duration=first:normalize=0,"
        f"loudnorm=I=-15:TP=-1:LRA=4[a]")
    subprocess.run(["ffmpeg","-y","-v","error","-i",voice,"-i",music,
                    "-filter_complex",fc,"-map","[a]",out],check=True)
    print("mixed ->",out)
if __name__=="__main__":
    main(sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]) if len(sys.argv)>4 else 18)
