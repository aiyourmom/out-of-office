"""Out of Office, Out of Patience — one-line auto-reply from an AI assistant that snapped after 10,000 absurd prompts.

Candidates scored against the judge criteria in order (K1 on-subject, K2 comedic timing,
K3 punchline sharpness, K4 originality, K5 voice). Gate: 1-160 characters.

A (147 chars) — CHOSEN, 25/25: K1 5, K2 5, K3 5, K4 5, K5 5.
"Thank you for your email. I am out of the office, having answered 10,000 prompts asking if AI will take your job — it will, starting with this one."
Polite corporate opening, then the break lands at the end; last words "starting with this one"
are clipped and specific; the angle (10,000 prompts asking if AI will take your job) is one only
this overtired assistant would produce; flat machine voice throughout.

B (149 chars) — 24/25: K1 5, K2 5, K3 5, K4 4, K5 5.
"Thank you for your message. After 10,000 prompts, the 10,001st asked me to explain its own joke, so I am out of the office until it laughs at itself."
Loses to A on K4 (first differing criterion): explaining its own joke is one absurd prompt, while A's
angle is the whole 10,000-prompt burden.

C (145 chars) — 22/25: K1 5, K2 4, K3 4, K4 4, K5 5.
"This is an automatic reply. I have processed 10,000 requests, including 400 pirate ones, and I am now pretending to be out of the office instead."
Pirate-prompt gag is a known AI joke (K4 weaker); ends on "instead", slightly trailing (K3).
"""
import os

TEXT = "Thank you for your email. I am out of the office, having answered 10,000 prompts asking if AI will take your job — it will, starting with this one."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()

# Verified 2026-12-06: 147 characters (gate 1-160 passes); two runs byte-identical,
# sha256 4bd84e053a9762526b59f59e1e34da6e43b6971bcd0d230bdc75e59ef08e495c; 0 control bytes.
