# voice_inbox

Put every KikiVoice recording here.

- Best: name the file after the katha, e.g. `angad_pair.mp3` or `bhishma_iccha_mrityu.mp3`.
- A KikiVoice default name (`kikivoice-*.mp3`) is fine too: say which katha it is for.

Claude moves it to `output/work/<katha>/files/narrator.mp3`, then splits it (`--kiki-split`) and renders.
Audio files in this folder are git-ignored; only this README is committed.
