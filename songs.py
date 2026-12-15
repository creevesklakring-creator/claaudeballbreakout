"""Public-domain melodies, one note per bounce. Notes are MIDI numbers (60 = middle C)."""
SONGS = {
    "twinkle": [60,60,67,67,69,69,67, 65,65,64,64,62,62,60, 67,67,65,65,64,64,62, 67,67,65,65,64,64,62, 60,60,67,67,69,69,67, 65,65,64,64,62,62,60],
    "ode_to_joy": [64,64,65,67,67,65,64,62,60,60,62,64,64,62,62, 64,64,65,67,67,65,64,62,60,60,62,64,62,60,60,
                   62,62,64,60,62,64,65,64,60,62,64,65,64,62,60,62,55, 64,64,65,67,67,65,64,62,60,60,62,64,62,60,60],
    "jingle_bells": [64,64,64,64,64,64,64,67,60,62,64, 65,65,65,65,65,64,64,64,64,62,62,64,62,67,
                     64,64,64,64,64,64,64,67,60,62,64, 65,65,65,65,65,64,64,64,67,67,65,62,60],
    "saints": [60,64,65,67, 60,64,65,67, 60,64,65,67,64,60,64,62, 64,64,62,60,60,64,67,67,65, 64,65,67,64,60,62,60],
    "mary_lamb": [64,62,60,62,64,64,64,62,62,62,64,67,67, 64,62,60,62,64,64,64,64,62,62,64,62,60],
    "frere_jacques": [60,62,64,60,60,62,64,60,64,65,67,64,65,67, 67,69,67,65,64,60,67,69,67,65,64,60, 60,55,60,60,55,60],
}


# Satisfying bounce sounds (Carter, Dec 9: "not all of these need to be songs, mix it up").
# Use one of these names as "song" in any config; each bounce gets a varied hit (pitch walks a pentatonic scale).
SFX = {
    "sfx_marble": "glassy marble clack",
    "sfx_pop": "bubble pop",
    "sfx_drop": "water drop plip",
    "sfx_chime": "soft glass chime",
    "sfx_kalimba": "kalimba pluck",
    "sfx_wood": "wood block knock",
    "sfx_tap": "soft ASMR tap",
}


# PAUSED (Carter, Dec 15): no melodies on wall bounces. Viewers said it doesn't sound like any song,
# just random notes. Any melody name in a config is swapped for a bounce sound. sfx_marble is banned (Dec 14).
SONG_PAUSE = {"twinkle": "sfx_wood", "ode_to_joy": "sfx_tap", "jingle_bells": "sfx_pop", "saints": "sfx_drop",
              "mary_lamb": "sfx_chime", "frere_jacques": "sfx_kalimba", "sfx_marble": "sfx_wood"}


def note(song, k, octave=0):
    song = SONG_PAUSE.get(song, song)
    if song not in SFX:
        song = "sfx_wood"
    if song in SFX:
        return f"sfx:{song}:{k}"
    m = SONGS[song][k % len(SONGS[song])] + 12 * octave
    return f"note:{440 * 2 ** ((m - 69) / 12):.2f}"
