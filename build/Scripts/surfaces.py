for k, h in dict(
    plaza="aca9a0",
    concrete="b7b6ae",
    roof="848983",
    tile="d2d1c8",
    base="868a81",
    park="51733a",
    lawn="729246",
    water="487577",
    woods="344f36",
    hill="435b38",
    hill2="496744",
    line="e5e4d7",
    amber="e7ae49",
    black="151d24",
    rubber="23272b",
    shadow="273139",
    bark="544235",
    leaf="456c2b",
    leaf2="76903b",
    leaf3="27492d",
    leaf4="567d34",
    leaf5="96a947",
    flowers="dc5270",
    blue="004e98",
    red="c4382f",
    gold="f0b336",
).items():
    mat(
        k,
        h,
        0.25 if k == "water" else 0,
        0.17 if k == "water" else 0.68,
        bump=1.5 if k in ["park", "plaza", "water", "hill"] else 0,
    )
mat("asphalt", "45484a", 0, 0.79, bump=34)
mat("tarmac", "55595a", 0, 0.81)
mat("alu", "bdc4c8", 0.76, 0.26)
mat("steel", "788691", 0.66, 0.27)
mat("chrome", "e0ded9", 0.83, 0.18)
mat("obsidian", "243746", 0.68, 0.135)
mat("glass", "437798", 0.78, 0.124)
mat("lobby", "806043", 0.31, 0.26, 0.16)
mat("warm", "ffcd86", 0, 0.3, 3.0)
mat("white", "fcfaf0", 0.12, 0.35, 0.26)
for i, h in enumerate(
    [
        "43627a",
        "567484",
        "73919d",
        "304d60",
        "547685",
        "264055",
        "8d9ba1",
        "b5b7af",
        "a5a194",
        "c8c3b6",
        "829399",
        "69685f",
    ]
):
    mat("wall" + str(i), h, 0.65 if i < 7 else 0.16, 0.18 if i < 7 else 0.54)
for i, h in enumerate(
    ["305875", "466981", "23425b", "52758d", "2e5063", "405361", "7795a1", "a77d50"]
):
    mat("pane" + str(i), h, 0.76, 0.095 + 0.017 * (i % 3), 0.22 if i == 7 else 0)
