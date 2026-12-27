#!/usr/bin/env python3
"""Writes features.html, one detailed page for each feature, and releases.html.

Edit PAGES for the features. The releases come from the app's own What's New file, in ../ezScales.
When a new version is public, change PUBLIC. Then run: python3 build_pages.py
"""
import json
import re
from datetime import date
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOTES = HERE.parent / "ezScales/ezScales/Resources/ReleaseNotes.json"
PUBLIC = "2.3.1"  # the newest version on the App Store
PAID = "After the 60 free days, this is part of the paid version: one payment, no subscription."

# file, menu name, title, introduction, card text, paid?, sections
# A section is (heading, screenshot or None, screenshot description, blocks).
# A block is a paragraph, a list of points, or a dict of name: explanation.
PAGES = [
("scales", "Scales", "Scales and the keyboard",
 "Choose a key and one of 38 scales. ezScales shows its notes on cards and on a playable keyboard, with the fingers to use and a plain description of how it sounds.",
 "38 scales, fingering, the keyboard, the dictionary and printable sheets.", False, [
  ("See and play a scale", "scale", "C major with note names, steps and finger numbers", [
    "Each note of the scale has a card with its letter, its Do Re Mi name and its place in the scale. Between the cards you see the size of each step: whole or half.",
    "Tap **Play** to hear the scale while the keys light up. Then play the same notes yourself.",
    ["Choose the right or left hand to see its finger numbers. 1 is the thumb and 5 is the little finger.",
     "Finger numbers cover the major and minor scales, apart from a few minor keys. Pentatonic, blues and the rarer scales have none yet.",
     "Read how the scale is built, how to practise it, and which key shares its notes.",
     "Show letter names, Do Re Mi or both, and hide the finger numbers if you know them."]]),
  ("Find the right scale", "scale-picker", "The scale picker, with a play button on every scale", [
    "Tap the scale’s name at the top left. Every card says how the scale sounds and has a play button, so you can hear it before you choose.",
    "Search for a name, such as Dorian, for a sound, such as dark or dreamy, or for a number, such as 5 notes. Star the scales you use most.",
    {"Core": "Major, natural minor, harmonic minor and melodic minor.",
     "Modes": "Dorian, Phrygian, Lydian, Mixolydian and Locrian.",
     "Blues & pentatonic": "Major and minor pentatonic, blues, major blues and Egyptian pentatonic.",
     "Jazz & film": "Lydian dominant, Altered, Lydian augmented, Mixolydian ♭6, Bebop dominant, Bebop major, Dorian ♭2 and Half-diminished.",
     "Symmetric": "Whole tone, chromatic, augmented and both diminished scales.",
     "World & exotic": "Phrygian dominant, Hungarian minor, Double harmonic, Harmonic major, Ukrainian Dorian, Neapolitan minor, Hirajoshi, In, In-sen, Kumoi and Yo."}]),
  ("Change key", "key-picker", "The key picker", [
    "Tap the key at the top left to choose another. The key and scale stay the same when you move between Scale, Chords, Progressions, Circle of 5ths and Explore, so everything on screen fits together."]),
  ("Jump to the related key", "guide-scale", "The Scale guide, pointing at the relative minor", [
    "Every major scale shares its notes with a minor one. Tap **Relative minor** to switch to it, such as from C major to A minor, and hear how the same notes can feel different."]),
  ("A keyboard that makes room", "mini-keyboard", "The small keyboard shows up to four octaves", [
    "The keyboard has two sizes, and you can hide it. The small one has slim keys shaped like those of a real mini keyboard, with up to four octaves. Songs remember their own keyboard size.",
    "Tap the pedal button to let notes ring after you lift your fingers. A sustain pedal connected through MIDI works too."]),
  ("Look up a musical term", "dictionary", "The musical dictionary", [
    "Tap the book in Scale to open the dictionary. Search for a word or choose a topic. Many terms have a play button, so you can hear an example."]),
  ("Print a sheet for the music stand", "reference-sheet", "A printable reference sheet", [
    "Tap the printer in Scale or Chords, pick portrait or landscape, then print the sheet or share it as a PDF.",
    {"Scale & chords": "One key on one sheet.", "Scale in 12 keys": "The same scale from every root.", "Chord types": "Every chord on one root."}]),
 ]),
("chords", "Chords", "Chords in your key",
 "See every chord that belongs to a key, hear it, and find out which notes it is made of.",
 "Every chord in a key, with its notes, inversions and Roman numeral.", False, [
  ("Every chord that fits", "chords", "The chords of a key, with G major selected", [
    "The Chords screen builds a chord on each note of the scale. Slide a finger across the cards to play them one after another. The keys light up, so you can copy the shape with your hand.",
    ["Switch between triads, with three notes, and 7th chords, with four.",
     "Try an inversion to change which note sounds lowest. It makes moving from chord to chord smoother.",
     "For a scale without chords of its own, such as a pentatonic, you see the chords of the major or minor scale it belongs to."]]),
  ("What the Roman numerals mean", "guide-chords", "The Chords guide, pointing at the symbols button", [
    "Numerals show where a chord starts in the scale. In C major, I is C, IV is F, V is G and vi is A minor. A progression written in numerals works in every key, which is why musicians use them.",
    "Capital letters are major chords and small letters are minor. The IV button in Chords opens a guide to all the symbols."]),
  ("Play along with a beat", "beat", "Beat and tempo", [
    "The metronome button at the top shows the tempo. Tap it for any tempo from 40 to 200 BPM and for clicks or drums. Hold it to turn the beat on or off. The button flashes on each beat, more strongly on the first beat of the bar."]),
 ]),
("progressions", "Progressions", "Chord progressions",
 "Hear the chord sequences behind pop, jazz, blues and soul, then ask for new ones that suit a mood.",
 "Classic progressions, 49 moods and chord substitutions.", False, [
  ("Learn from the classics", "progressions", "A happy progression playing in C major", [
    "Choose a progression, tap **Play** and follow the chords as they light up. Each one has a short note on why it works.",
    ["Major keys include the classic three-chord progression, jazz ii–V–I, 12-bar blues, a gospel cadence, a soul loop and a tritone substitution.",
     "Minor keys include the Andalusian, minor blues, Aeolian rock, a minor lament and the Neapolitan cadence.",
     "Change the key and the chords follow. Loop them and set your own tempo to practise."]]),
  ("Write one for a mood", None, "", [
    "Pick a mood and ezScales writes a progression in your key, and changes the scale to suit it. Tap the mood again for another one, and choose 4, 8 or 12 bars. There are 49 moods in seven groups:",
    {"Everyday": "Happy, Sad, Dreamy, Dark, Romantic, Nostalgic, Playful, Mysterious, Tense, Chill, Golden and Bittersweet.",
     "Widescreen": "Cinematic, Heroic, Horizon, Stillness, Candlelit, Cathedral and Aurora.",
     "Neon": "Nightdrive, Arcade, Afterglow, Hologram and Liftoff.",
     "Dancefloor": "Rooftop, Basement, Warehouse, Strobe, Euphoria, Strut and Mirrorball.",
     "After Hours": "Velvet, Honey, Raindrop, Sunday, Seabreeze, Speakeasy, Vinyl, Noir and Blue Hour.",
     "Overdrive": "Punk, Heavy, Industrial and Fury.",
     "Experimental": "Glitch, Mirror, Spiral, Morph and Prism. Mirror plays the first half backwards. Prism plays the same chord in three keys."},
    "Moods with richer harmony, such as Dreamy and Speakeasy, switch to 7th chords and add colours of their own. Switch back to triads to hear the plain version."]),
  ("Rearrange it", "edit-progression", "Rearranging a progression", [
    "Move the chords into another order until the progression sounds right to you."]),
  ("Swap a chord and compare", "guide-progressions", "The Progressions guide, pointing at the chords", [
    "Double-tap a chord to open its substitution wheel. Choose another chord, then play **A**, **B** or both, together with the chords around it. Keep the change only if you like it.",
    "A is the original and B is the change. The one you are hearing lights up."]),
  ("Take it into a song", None, "", [
    "**Add to Song** puts the progression into a new or existing song. **Grow Song** writes a whole song around it. Both are part of [writing songs](song-ideas.html)."]),
 ]),
("circle-of-fifths", "Circle of Fifths", "The circle of fifths",
 "The circle puts related keys next to each other. It shows which chords two keys share, and which key to try next.",
 "See how keys are related and which chords they share.", False, [
  ("Tap a key to go there", "circle-of-fifths", "The circle of fifths with E minor selected", [
    "Major keys are on the outer ring, with their relative minors on the inner ring. Tap one and the whole app changes to that key.",
    ["Each step clockwise goes up a fifth. Neighbouring keys share six of their seven notes.",
     "The chords of the chosen key are coloured on the circle and shown on cards with their notes.",
     "Below them are the chords of the relative key, so you can compare the two.",
     "Tap or slide across the cards to hear the chords without changing key."]]),
  ("How it helps you write", "guide-circle", "The Circle of 5ths guide, pointing at the circle", [
    "Slide around the rings to travel between keys. The coloured slices are the chords of the key you are in, and you can see them change as you go.",
    "Keys that are close together have many chords in common, so moving between them sounds natural. Choose a neighbour when a bridge needs a gentle lift, or a key across the circle for a surprise."]),
 ]),
("explore", "Explore", "Explore",
 "Play some notes and find out what they are. Explore names your chord, shows the scales that fit and suggests what to play next.",
 "Name a chord, find matching scales and build a progression.", True, [
  ("What am I playing?", "explore-starter", "A chord with its matching scales and suggestions", [
    "Tap keys on the screen to select them. Explore names the chord and its inversion. **Matching scales** lists the scales that contain your notes, and tapping one uses it in the whole app.",
    "**Try next** suggests chords that follow well. Listen to each one, tap **Use** to add it, or tap **Shuffle** for others.",
    "Each suggestion says how it feels, such as Returns home or Builds anticipation, and plays after your last chords. Choose **Resolve**, **Build**, **Continue**, **Soften** or **Surprise** to steer them."]),
  ("Start from anything", None, "", [
    "An empty progression offers four ways in: some notes, a melody, a feeling or a surprise. As your chords grow, **What next?** offers one step to try."]),
  ("Compare two scales", None, "", [
    "Hear your scale and a matching one as A and B, and see on the keyboard which notes they share. Try the new one before you use it in the whole app."]),
  ("Build a progression", "explore", "A progression in Explore", [
    "Add chords from the row of chords in your key, from a suggestion or from the keyboard. They play in the order you see them, and **Loop** repeats them.",
    "Drag a chord by its three lines to move it. **Undo** takes back each change.",
    "Show the tension curve to see where the progression feels settled or restless. Or turn on **Listen to MIDI** and play the chords in from a MIDI keyboard."]),
  ("Shape each chord", "guide-explore", "The Explore guide, pointing at a chord", [
    "Tap a chord in your progression to hear it and open its menu:",
    {"Inversion and octave": "Choose the lowest note, and how high the chord sits.",
     "Length": "From 1 to 4 beats for this chord, or the length you set for all of them.",
     "Pattern": "Play the chord as a rhythm, an arpeggio or a groove. See [chord patterns](songs.html#chord-patterns).",
     "Replace": "Open the chord wheel to swap the chord, or to add one before or after it. You can hear it in place first.",
     "Duplicate and delete": "For one chord, or for several with **Select**."},
    "You can copy one chord’s octave, inversion, length or pattern to all the others."]),
  ("Swap a chord with the circle of fifths", "explore-chord-wheel", "The chord wheel for a chord in Explore", [
    "Double-tap a chord’s name, or touch and hold it, to open a wheel made for that chord. Your chord is in the centre, with others that could go there around it.",
    {"Inner ring": "The chord’s closest neighbours on the [circle of fifths](circle-of-fifths.html): its relative, a fifth up and a fifth down.",
     "Outer ring": "Other choices, such as suspended, borrowed and extended chords."},
    "Tap a chord to hear it and read why it works. Play **A** and **B** to compare them with the chords on either side, then replace your chord, or add the new one before or after it.",
    "**Change root**, **Major**, **Minor** and **Dom 7** put another chord in the centre, and the rings change to match."]),
  ("Find chords for a melody", "harmoniser", "Suggested chords for a melody", [
    "Tap **Harmonise**, then **Record**. After four clicks, play your melody one note at a time. ezScales suggests chords for each part and shows how much of the melody each chord contains. Swap any of them, then add the result to your progression.",
    "Turn the click off to play freely."]),
  ("Send it to a song", "explore-add-to-song", "Adding a progression to a song", [
    "**Add to Song** carries the chords and their lengths into a new or existing song. **Grow Song** uses them as the start of a whole song. See [ideas for songs](song-ideas.html).",
    "Both are in **Create Song**, where you can also start a verse with your chords. Listen before you choose."]),
  ("Keep it for later", None, "", [
    "**Save Idea** keeps a progression in **My Ideas**, with its sound and rhythm. Give it a name, colour and mood, combine it with others, or drag it into a song."]),
 ]),
("song-ideas", "Song ideas", "Start a song",
 "An empty page is the hardest part. ezScales gives you three ways to start: a map of chords, a sketch from a mood, or a progression you already like.",
 "The Chord Map, Sketch a Song and Grow Song.", True, [
  ("Find chords on the Chord Map", "chord-map", "The Chord Map", [
    "The big bubbles are the main chords of your scale. Borrowed and more adventurous chords float around them. Tap a bubble to hear it, and collect the ones you like.",
    ["Drag a bubble to **Your chords**, or tap it and tap **Add**.",
     "Slide across several bubbles to hear them as a path, then keep the whole path.",
     "Put the chords in your section, or tap **Grow the rest** to have the other sections written too."],
    "The map is part of **Add chords**. Chords go straight into your section, and you see where each one will land before you add it."]),
  ("Look for a richer chord", "guide-chord-map", "The Chord Map guide", [
    "Touch and hold a bubble to open variations of that chord, and hear each one before you keep it."]),
  ("Sketch a song from a mood", "song-sketch", "Choosing a mood and a shape", [
    "Choose a mood, a tempo, a key and a song shape. You can also choose the way the chords are played, keep one instrument throughout, leave out the bass or drums, and give a section its own scale, sound and beat."]),
  ("Safe or surprising?", "guide-sketch", "The Sketch a Song guide, pointing at the levels", [
    "Decide how far the song may go from what you expect:",
    {"Familiar": "Well-known chord moves.",
     "Curious": "Some borrowed and richer chords.",
     "Adventurous": "Chords that pull towards the next one, uneven phrases and a bridge in another key.",
     "Wild": "Jumps to distant keys, and unusual pairs of instruments."},
    "The song remembers its level, so the dice keeps writing in the same spirit."]),
  ("Compare three ideas", "song-ideas", "Three ideas to compare", [
    "**Hear ideas** plays two bars of each section with the keys lit up. A line under each idea says what makes it different. Ask for three more as often as you like. Nothing is saved until you choose one.",
    "Every section arrives with chords, bass, a chord part and drums, ready to change. Tap the dice to rewrite one section or the whole song, and lock the sections you want to keep.",
    "The dice and locks are in every song, also the ones you write yourself. Each roll becomes a new take, so the version you had stays."]),
  ("Try another chord in the song", "song-chord-wheel", "The chord wheel for a chord in a song", [
    "Once you have chosen an idea, you can change any chord in it. Double-tap one to open its wheel. The inner ring shows its closest neighbours on the [circle of fifths](circle-of-fifths.html), and the outer ring has other chords that could take its place.",
    ["The suggestions follow the section’s own key and the chord that comes next.",
     "Tap a chord to hear it with the section’s instrument, and read why it works.",
     "Play **A** and **B** to compare the two, then tap **Apply** if you like the change."]]),
  ("Grow a song from your own chords", None, "", [
    "**Grow Song**, in Progressions and Explore, starts from your progression. Choose the section that plays it, a mood and a shape, and the other sections are written from its chords. Use the Chord Map to pick chords for a certain section, such as the bridge.",
    "If you gave your chords patterns in Explore, they come along, and the intro and outro echo them.",
    "In Explore, Grow Song is **Build around my chords** in **Create Song**."]),
  ("Build a chorus from your verse", None, "", [
    "Make a chorus, bridge, pre-chorus, intro or outro from a section you have. Choose **Familiar**, **Uplifting** or **Contrasting**, and hear it straight after the verse."]),
 ]),
("songs", "My Songs", "Arrange a song",
 "My Songs is where chords become a song. Build it from verses, choruses and bridges, and give each one its own sound.",
 "Sections, chord patterns, bass, drums, breaks, takes and the mixer.", True, [
  ("All your songs in one place", "my-songs", "My Songs, with an emoji and a colour for each song", [
    "Each song has a card with its key, tempo, sections and first chords. Give it a colour and one of 340 emojis. Songs save by themselves, on your iPad.",
    "**New Song Like This** starts an empty song with the sections, scales and sounds of one you already have."]),
  ("Listen without opening it", "play-from-list", "Playing a song from the list", [
    "Tap play on a card to hear the whole song. The card shows the section and chord you are hearing."]),
  ("Build it from sections", "song", "A song arranged in sections", [
    "Add a verse, chorus or bridge, fill it with chords and set how many times it repeats. A section can have its own scale, instrument, bass and beat.",
    ["Choose 4/4, 3/4, 2/4, 6/8, 5/4, 7/8 or 12/8 time.",
     "Keep editing while the song plays. Changes come in at the next bar."]]),
  ("Reuse what you made", "guide-section", "The song guide, pointing at a section’s menu", [
    "Open a section’s menu to do more with it:",
    ["Change one chorus, then give the same music to every chorus.",
     "Copy only the sound of a section to others: the instrument, beat, bass, pattern or volumes.",
     "Add another take of the section to try a different version."]]),
  ("Add any chord", None, "", [
    "Tap **Add chords** in a section for one window with every way to find a chord. Hear it, see where it goes, and add as many as you like without leaving.",
    {"Chords": "The ones already in your song, just as you voiced them, and more from the section’s key.",
     "Build": "Any root, chord type and bass note, or the notes you pick yourself.",
     "Map": "The [Chord Map](song-ideas.html), with your section’s chords above it.",
     "Type chords": "Names such as Cmin7, F#5 or C/D, under **More**."}]),
  ("Change a chord", "chord-tools", "Tools for the selected chord", [
    "Tap a chord to open its tools: replace it, change its inversion, octave or length, give it a pattern, or play the song from there. Double-tap it to try substitutions before and after. Drag it to move it, or into another section to leave a copy."]),
  ("Chord patterns", "chord-patterns", "Choosing an arpeggio for a chord", [
    "A chord doesn’t have to be a block of notes. Give a pattern to one chord, a section or the whole song:",
    {"Whole chord": "30 rhythms, from held chords and ballads to bossa, swing and house stabs.",
     "Arpeggios": "One note at a time: up, down, rolling, skipping or scattered.",
     "Broken chords": "The chord in groups, such as Alberti, rocking or fingerpicked.",
     "Moving chords": "Chords that climb, fall, sway or resolve.",
     "Electronic": "Synth lines, echoes and bells.",
     "Grooves": "Low notes and chords together: lo-fi, neo-soul, Afrobeats, reggaeton, montuno and more."},
    "Many patterns let you change the speed, range and length. **Probability** plays the lighter notes only some of the time, so a loop keeps changing a little."]),
  ("Draw your own pattern", "pattern-editor", "Drawing a pattern on the step grid", [
    "Tap steps on a grid, with a row for each note of the chord. Tap again for an accent, or drag to hold a note. Start from a ready-made pattern if you like, and save yours for other chords."]),
  ("Shape a chord’s sound", "chord-sound", "The sound of one chord, with a filter and effects", [
    "**New in 2.3.2:** open a chord’s pattern and tap **Sound**. Change it while the preview plays:",
    {"Instrument": "Any of the 265 sounds, for this chord alone.",
     "Filter": "Make the sound darker or brighter.",
     "Reverb, Delay and Drive": "Space, echoes and grit for one chord."}]),
  ("Save the sounds you make", "sound-presets", "Sound presets", [
    "**New in 2.3.2:** tap **Presets** to keep an instrument with its effects under a name of your own, then use it on other chords."]),
  ("Make a sound move", "chord-modulation", "Modulation for one chord", [
    "**New in 2.3.2:** **Modulation** sweeps the filter in time with your song, or opens it with each strike. You can also set how quickly the chord fades in and out."]),
  ("Automate it step by step", "pattern-automation", "Filter settings for each step of a pattern", [
    "**New in 2.3.2:** in a pattern you draw, switch to **Automation** and give any step its own filter settings. Steps you don’t mark keep the chord’s sound."]),
  ("Transpose a song", "transpose-song", "Moving a song from C major to D major", [
    "**New in 2.3.2:** move the whole song up or down to another key, or by an octave, and hear it before you apply it. A single section can move by an octave too."]),
  ("Bass and accompaniment", None, "", [
    "The bass follows your chords, so it changes when they do. Choose root and fifth, walking, groove, octaves, arpeggio or melodic, ask for a new variation, or write your own in steps. **Suggest a layout** varies the parts from bar to bar to suit a verse, chorus or bridge.",
    "Tap **Bass** in the playback bar to give the whole song one bass sound and bassline, or hold it to turn the bass on or off. A section can still have its own. Sounds are on cards you can hear and star, and basslines show their notes."]),
  ("Breaks and drum fills", "breaks", "Adding a break at the end of a section", [
    "Lead into the next section. The drums can drop out, the chords or the drums can play alone, or everyone can stop after one hit. Choose how long the break lasts, add a fill, and decide whether a crash opens the next part.",
    "Tap **Add breaks for me** under a song’s last section to add breaks and fills between all its sections. Breaks you already have stay."]),
  ("Record a melody", None, "", [
    "Record a tune over a section’s chords after a count-in. Change its notes and timing, keep other takes, mute it, or try new chords under it."]),
  ("Shape the whole song", None, "", [
    "Work on the song as a whole. You hear the energy, transitions and suggestions before you keep them:",
    {"Song structure": "See every section by its length. Move, repeat or duplicate them, or turn a verse and chorus into one of five arrangements.",
     "Song energy": "Drag a curve to make sections calmer or busier, and lock the parts you want to keep.",
     "Transitions": "Lead into the next section with a drum fill, a silence, a rising arpeggio, a build-up and more.",
     "Review Song": "Suggestions for repeats, contrast, key changes and endings."},
    "If you want fewer buttons, choose **Simple** in **Song tools**."]),
  ("Mix it", "mixer", "The mixer", [
    "Balance the volumes for the whole song or for one section. **Humanise** adds small changes in timing and touch, so playback sounds less mechanical."]),
  ("Try things without losing anything", "guide-checkpoints", "The song guide, pointing at checkpoints", [
    {"Takes": "Keep up to six versions of a section, A to F, and switch between them while you listen. The dice puts each roll in a new one.",
     "Checkpoints": "Save the song as it is, change anything you like, and go back later. The version you leave is saved too.",
     "Undo and redo": "They work while the song plays."}]),
 ]),
("read-and-share", "Read & share", "Read, print and export a song",
 "Open a song as chords with your lyrics or as sheet music, play along with it, and send it to people or to other apps.",
 "Lyrics, sheet music, PDF, audio, MIDI and Ableton Live.", True, [
  ("Follow the score", "song-score", "A song as a score while it plays", [
    "Tap the page button on a song’s card and choose **Score**. It shows the notes your chords and bass play on two staves, with chord names, repeats and the time signature. Drums aren’t written.",
    ["The page follows the music. Tap any bar to start there.",
     "Very free rhythms are written a little more simply than they sound."]]),
  ("Practise the hard part", "guide-song-view", "The song view guide, pointing at Repeat section", [
    "Repeat one section until your hands know it, and slow the music down while you learn. Neither changes the song itself."]),
  ("Or just chords and words", "song-chords", "Chords and lyrics that follow the music", [
    "**Chords** shows each bar with its chord, its notes and your lyrics. It suits singing along or playing from a music stand."]),
  ("Write the lyrics", "song-lyrics", "Lyrics while a song plays", [
    "Every section has room for lyrics or notes. They appear on the section and above the playback controls while it plays. You can share them as text."]),
  ("Print or share a PDF", "song-share", "Sharing sheet music", [
    "Choose chords, score or both, with or without lyrics, and the paper size. Then print the pages or share the PDF."]),
  ("Export the music", None, "", [
    {"Audio": "The finished song with its sounds and effects, with or without the beat.",
     "MIDI": "For GarageBand, Logic Pro and most other music apps. The beat, bass and keys are on separate tracks.",
     "Ableton Live Set": "For Live 11 or later on a computer. Each instrument, bass sound and drum kit has a track of its own."},
    "MIDI files and Live Sets hold the notes, not the sounds, so you choose the instruments in the other app."]),
  ("What stays free", None, "", [
    "You can always play, view, export and delete the songs you made, also after the 60 free days and without paying."]),
 ]),
("sound", "Sound", "Sounds, beats and effects",
 "Choose from 265 instrument sounds, play along with drums and shape everything with effects.",
 "265 sounds, drum patterns, effects, MIDI keyboards and AirPlay.", False, [
  ("265 instrument sounds", "sounds", "Instrument sounds in families", [
    "Sounds are grouped in families: pianos, electric pianos and mallets, organs, guitars, basses, strings, choirs, brass, reeds, flutes, synths, world instruments, percussion and more. Search for a name and star your favourites.",
    {"Kawai Upright": "A real living-room piano.", "Rhodes Mark I": "A warm electric piano, recorded from soft to hard.",
     "Spanish Guitar": "Real nylon strings.", "Lately Bass": "A punchy synth bass."}]),
  ("Clicks and drums", "drums", "Drum patterns", [
    "Practise with a simple click, or play along with drums in styles such as rock, pop, funk, disco, house, boom bap, trap, reggae, bossa nova, samba, jazz and waltz. Set the volume and balance, and any tempo from 40 to 200 BPM."]),
  ("One button for the beat", "guide-beat", "The guide, pointing at the beat and tempo button", [
    "The same button is at the top of every main screen. Tap it for the tempo, drum patterns, volume and count-in, or touch and hold it to turn the beat on or off."]),
  ("Effects", "effects", "Instrument effects", [
    "The instruments and the beat have their own effects. In a song, a section can have effects of its own too.",
    {"Reverb": "13 spaces, from a small room to a cathedral.", "Delay": "Echoes, by hand or in time with the tempo.",
     "Distortion": "Crunch, Fuzz, Lo-fi and Old phone.", "EQ": "Turn the low, middle and high sounds up or down.",
     "Tone and Punch": "Make the sound darker, and even out loud and quiet notes."},
    "Tap **Preview** to hear your changes. Effects are part of exported audio."]),
  ("Connect a keyboard or a speaker", None, "", [
    ["Play ezScales from a USB or Bluetooth LE MIDI keyboard, with its sustain pedal.",
     "Send the sound to an AirPlay speaker or Apple TV with the button at the top of the screen. The highlighted chords wait for the speaker, but keys you press are heard a moment late. For playing along, use the iPad speaker or wired headphones."]]),
 ]),
("themes", "Themes & help", "Themes, guides and settings",
 "Make ezScales look the way you like, and find help on the screen where you need it.",
 "Fourteen themes, guides on each screen and your privacy.", False, [
  ("Fourteen themes", "themes", "Choosing a theme", [
    "The keyboard, the cards and the background all change together.",
    {"Retro": "Boom Bap and Night Pads look like classic drum machines. Boom Bap is the default.",
     "Multicolour": "Fruit Salad, Macaron, Neon Arcade and Liquorice.",
     "Light": "Ivory, Sky, Mint and Pastel.",
     "Dark": "Midnight, Inverse, Concert Black and Studio."},
    "In the multicolour and retro themes, colours have a meaning. Each kind of chord has its own, and so do verses, choruses and bridges."]),
  ("A guide on each screen", "guide-my-songs", "The My Songs guide, pointing at the page button", [
    "Tap the question mark for a short guide. An arrow points at one control at a time, including the double taps, holds and menus that are easy to miss. Where it says **Try it now**, you can have a go before you move on.",
    "**Help** in Settings answers common questions, and you can search it. **What’s New** lists what changed in each version."]),
  ("Private and offline", None, "", [
    "ezScales works without an internet connection or an account. There are no ads and it collects no data. Your songs stay on your iPad, so keep a device backup if you want to recover them later. See the [privacy policy](privacy.html)."]),
 ]),
]


def text(value):
    value = escape(value, quote=False)
    value = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", value)
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', value)


def block(item):
    if isinstance(item, list):
        return "<ul>" + "".join(f"<li>{text(i)}</li>" for i in item) + "</ul>"
    if isinstance(item, dict):
        return "<dl>" + "".join(f"<div><dt>{text(k)}</dt><dd>{text(v)}</dd></div>" for k, v in item.items()) + "</dl>"
    return f"<p>{text(item)}</p>"


def slug(heading):
    return re.sub(r"[^a-z0-9]+", "-", heading.lower()).strip("-")


def document(title, description, main):
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} · ezScales</title>
<meta name="description" content="{escape(description)}">
<link rel="icon" href="icon.png">
<link rel="stylesheet" href="style.css">
<link rel="stylesheet" href="guide.css">
<link rel="stylesheet" href="viewer.css">
<script src="viewer.js" defer></script>
</head>
<body class="guide-page">
<header class="site-header wrap">
  <a class="brand" href="./"><img src="icon.png" width="68" height="68" alt="">ezScales</a>
  <nav aria-label="Main navigation">
    <a href="features.html"{' aria-current="page"' if title == "Features" else ""}>Features</a>
    <a href="releases.html"{' aria-current="page"' if title == "Releases" else ""}>Releases</a>
    <a href="support.html">Support</a>
    <a href="privacy.html">Privacy</a>
  </nav>
</header>
<main class="wrap">
{main}
</main>
<footer class="site-footer wrap">
  <span>© 2026 Christos Christodoulidis</span>
  <nav aria-label="Footer navigation"><a href="features.html">Features</a><a href="releases.html">Releases</a><a href="support.html">Support</a><a href="privacy.html">Privacy</a></nav>
</footer>
</body>
</html>
"""


def picture(name, alt, lazy=True):
    return (f'<figure><a class="tablet" href="screens/{name}.webp" aria-label="Enlarge: {escape(alt)}"><img src="screens/{name}.webp" '
            f'width="1800" height="1350" alt="{escape(alt)}"{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""}></a>'
            f"<figcaption>{escape(alt)}</figcaption></figure>")


# Shown on the pages that describe features of the next version. Empty the list once it is public.
COMING = '<p class="note">Features marked New in 2.3.2 are on their way to the App Store.</p>'
COMING_PAGES = ["songs"]



def number(version):
    return [int(part) for part in version.split(".")]


# The new features to show first, for each version, with a picture or None. The rest fold away.
HIGHLIGHTS = {
    "2.3.2": {"A sound for each chord": "chord-sound", "Save the sounds you make": "sound-presets", "Sounds that move": "chord-modulation",
              "Change the sound step by step": "pattern-automation", "Transpose a song": "transpose-song"},
    "2.3.1": {"One place for chords": None, "Any chord you like": None, "Reuse chords from your song": None},
    "2.3": {"Four ways to start in Explore": None, "My Ideas": None, "Melodies in your songs": None,
            "A chorus from your verse": None, "Draw the energy": None, "Transitions between sections": None},
    "2.2": {"Dice and locks in every song": None, "One bass for the whole song": None, "Add breaks for me": None},
    "2.1": {"Chord Map": "chord-map", "Read and play along": "song-score", "Scale picker": "scale-picker",
            "Two Retro themes": "themes", "Breaks and fill-ins": "breaks", "Beat and tempo on every screen": "beat"},
    "2.0": {"28 more moods": "progressions", "Four multicolour themes": "circle-of-fifths", "Guides on each screen": "guide-explore"},
    "1.0": {"Learn": "scale", "Explore": "explore", "My Songs": "song", "Play and share": "reference-sheet"},
}


def count(number, one, many):
    return f"{number} {one if number == 1 else many}"


def releases():
    if not NOTES.exists():
        print("releases.html is unchanged:", NOTES, "is missing")
        return
    notes = json.loads(NOTES.read_text())["releases"]
    intro = "What is new in each version of ezScales."
    jump = "".join(f'<a href="#v{r["version"]}">{r["version"]}</a>' for r in notes)
    out = [f'<div class="intro"><h1>Releases</h1><p>{intro}</p><nav class="versions" aria-label="Versions">{jump}</nav></div>']
    for release in notes:
        version = release["version"]
        if number(version) > number(PUBLIC):
            when = '<span class="badge soon">On its way to the App Store</span>'
        else:
            when = '<span class="badge">On the App Store</span>' if version == PUBLIC else ""
            if release["date"]:  # empty until the public date is in ReleaseNotes.json
                day = date.fromisoformat(release["date"])
                when += f'<time datetime="{day}">{day.day} {day:%B %Y}</time>'
        kinds = {k: [i for i in release["items"] if i["kind"] == k] for k in ("new", "improved", "fixed")}
        pictures = HIGHLIGHTS.get(version, {})
        missing = pictures.keys() - {i["title"] for i in kinds["new"]}
        assert not missing, f"{version} has no new feature called {missing}"
        texts = {i["title"]: i["text"] for i in kinds["new"]}
        cards = "".join("<li>" + (f'<a href="screens/{shot}.webp" aria-label="Enlarge: {escape(title)}"><img src="screens/{shot}.webp" width="1800" height="1350" alt="" loading="lazy"></a>' if shot else "")
                        + f"<h3>{text(title)}</h3><p>{text(texts[title])}</p></li>" for title, shot in pictures.items())
        more = [i for i in kinds["new"] if i["title"] not in pictures]
        folds = ""
        for items, one, many in ((more, "more new feature", "more new features"),
                                 (kinds["improved"], "improvement", "improvements"), (kinds["fixed"], "bug fix", "bug fixes")):
            if items:
                folds += (f"<details><summary>{count(len(items), one, many)}</summary>"
                          + block({i["title"]: i["text"] for i in items}) + "</details>")
        out.append(f'<section class="release" id="v{version}"><header><h2>{version}</h2><div><p class="summary">{text(release["summary"])}</p>'
                   f'<p class="when">{when}</p></div></header>'
                   + (f'<ul class="highlights">{cards}</ul>' if cards else "") + folds + "</section>")
    out.append('<p class="next"><a href="features.html">See how every feature works</a></p>')
    (HERE / "releases.html").write_text(document("Releases", intro, "\n".join(out)))


def main():
    for i, (file, menu, title, intro, _, paid, sections) in enumerate(PAGES):
        tabs = "".join(f'<a href="{p[0]}.html"{" aria-current=" + chr(34) + "page" + chr(34) if p[0] == file else ""}>{escape(p[1])}</a>'
                       for p in PAGES)
        out = [f'<nav class="topics" aria-label="Features">{tabs}</nav>',
               f'<div class="intro"><h1>{escape(title)}</h1><p>{text(intro)}</p>']
        if paid:
            out.append(f'<p class="note">{PAID}</p>')
        out.append((COMING if file in COMING_PAGES else "") + "</div>")
        shown = 0
        for heading, shot, alt, blocks in sections:
            body = "".join(block(b) for b in blocks)
            kind = "topic" if shot else "topic plain"
            figure = picture(shot, alt, shown > 0) if shot else ""
            shown += bool(shot)
            out.append(f'<section class="{kind}" id="{slug(heading)}"><div class="copy"><h2>{escape(heading)}</h2>{body}</div>{figure}</section>')
        after = PAGES[(i + 1) % len(PAGES)]
        out.append(f'<p class="next"><a href="features.html">All features</a><a href="{after[0]}.html">Next: {escape(after[2])}</a></p>')
        (HERE / f"{file}.html").write_text(document(title, intro, "\n".join(out)))
    cards = []
    for file, menu, title, intro, card, paid, sections in PAGES:
        shot = {"song-ideas": "chord-map", "read-and-share": "song-score", "explore": "explore"}.get(
            file, next(s[1] for s in sections if s[1]))
        cards.append(f'<a class="card" href="{file}.html"><img src="screens/{shot}.webp" width="1800" height="1350" alt="" loading="lazy">'
                     f"<h2>{escape(title)}</h2><p>{escape(card)}</p></a>")
    intro = "What ezScales does, screen by screen. Choose a topic to see how it works."
    (HERE / "features.html").write_text(document("Features", intro,
        f'<div class="intro"><h1>Features</h1><p>{intro}</p></div>\n<div class="cards">' + "\n".join(cards) + "</div>"))
    releases()


main()
