import bpy, os

D = bpy.data
s = bpy.context.scene
R = os.path.dirname(D.filepath) + "/"
assert D.filepath.endswith("Shenzhen_Night_Fast.blend")
seq = s.sequence_editor or s.sequence_editor_create()
assert not len(seq.strips)
song = seq.strips.new_sound(
    "Futian After Dark • original score 120 BPM",
    R + "Assets/Futian_After_Dark.wav",
    1,
    1,
)
song.volume = 0.70794578
song.sound.pack()
song.sound.filepath = "//Assets/Futian_After_Dark.wav"
s.render.use_sequencer = False
s["Music"] = "Futian After Dark • original music, 48 kHz stereo, 120 BPM"
s["Edit"] = (
    "3 second opening to cover the original 6 second aerial descent. Street at 7s. Extended closing glide and light show."
)
s.frame_set(1)
print("SOUND", song.frame_final_duration, song.sound.packed_file is not None)
bpy.ops.wm.save_as_mainfile(filepath=D.filepath, compress=True)
