"""Lock the Character, Lock the Look - reusable AI video formula."""
import os

LINES = [
    "LOCKED LOOK: Nila (original), same every shot.",
    "1 BIBLE: 12, round face, amber eyes, teal bob+coral streak,",
    "freckle triangle, mustard hoodie, indigo shorts, 1:4 head:body;",
    "palette #0E7C86 #FF6B5B #F2B705. Ref sheet: front/3-4/side/",
    "back, 6 expr, outfit, swatches; freeze it.",
    "2 PROMPT: [anchors verbatim][action][35mm eye-level push-in]",
    "[window key+warm rim][flat 2D cel]; neg: morph, outfit/hair",
    "change, extra fingers/text. Swap action/camera.",
    "3 LOCK: seed 421337+ref image/shot; LoRA .75/IP-Adapter .8;",
    "wardrobe/props/bg fixed; cut on action, eyeline match,",
    "last frame=next first.",
    "4 SOUND: one voice ID, alto +2st, 150wpm; dialog first,",
    "lip-sync <80ms; amb -28dB, music -18dB duck -6dB, SFX on beats.",
    "5 QC: reject anchor drift; deflicker+temporal denoise;",
    "face drift: rerun, stronger ref. Upscale 2x 1080p, interp 24fps;",
    "H.264 CRF16, AAC 192k, -14 LUFS; log seed/refs.",
    "6 FIX drift: ref weight up. Flicker: motion down+smooth.",
    "Voice: reuse ID. Lip-sync: align wave, trim 1-2f.",
]

ENTRY = "\n".join(LINES)


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
