import os

TEXT = """LOCK FORMULA—Nia(original):teal bob,amber eyes,cream hoodie,red scarf,4-head chibi.
1 REF:front/¾/side/back;smile/angry/sad/wow;walk/point/sit.Lock face,hair shape,outfit,4-head ratio,palette#0FA3A3/#FFD9B3/#FFF3E0/#E63946=NIA_v1,no redesign.
2 PROMPT:[NIA_v1]+1 action+emotion+cam(35mm,eye-level,med)+light(soft left,5600K)+style(flat2D,thick outline)+NEG:outfit/hair change,extra fingers,drift,text.Vary action/bg.
3 CONTINUITY:fixed seeds;ref every shot;LoRA.75+face adapter.8;same props/bg palette;cut on action,match eyeline/direction;dissolve=time-skip only.
4 VOICE:1 profile(young F,pitch+2,rate.95),clone/reuse;≤12chars/s,.3s pauses;viseme lip-sync,check M/B/P closure;room-40dB,music-18dB under voice,SFX on action.
5 QC:lock→2x upscale→24fps interpolate;denoise+mask repaint vs flicker;check face/hands at cuts;1080×1920,H.264 CRF18,AAC48kHz.
6 FIX:drift→adapter↑/denoise↓;outfit swap→tokens+ref;lip off→re-time audio;flicker→seed lock/motion↓.
TEST:3 frames=same Nia+voice,else redo shot."""


def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
