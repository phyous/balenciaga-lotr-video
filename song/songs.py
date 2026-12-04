"""One Does Not Simply Walk — Balenciaga x Lord of the Rings runway techno. Shire → Mordor. Twist: the eagles."""
CLEAN = ['clean punchy mix', 'uncluttered arrangement', 'professional mastering', 'great production quality', 'memorable catchy topline']
NEG = ['lo-fi', 'muddy mix', 'cluttered arrangement', 'off-key vocals', 'mumbled lyrics', 'country', 'rock guitars']
def c(text, secs, styles, neg=None):
    return {'text': text, 'duration_ms': int(secs * 1000), 'positive_styles': styles, 'negative_styles': neg or NEG}
B = 60 / 124 * 4  # one bar at 124 bpm

SONGS = [
 dict(slug='walk', title='One Does Not Simply Walk', bpm=124, scene='mordor', chop='WALK',
      desc='124 BPM · dark runway techno · deadpan female vocal',
      story='The Fellowship walks from the Shire to Mount Doom like it is the last look of the show.', chunks=[
  c("[Intro]\n{dark runway techno, lone tin whistle melody, deep kick fading in}\nIt's a dangerous business\nGoing out your door", 8 * B,
    ['dark minimal runway techno', 'high fashion show soundtrack', '124 bpm', 'F minor', 'deadpan cool half-spoken female vocal', 'airy celtic tin whistle motif', 'deep rolling bassline', 'crisp enunciated vocals'] + CLEAN),
  c("[Verse 1]\nBag End at dawn and I'm already late\nRing on a chain and it's a heavy weight\nNine men in black on the Brandywine road\nPack light, darling, it's a long way to go", 16 * B,
    ['hypnotic four-on-the-floor', 'deep rolling techno bass', 'deadpan cool female vocal', 'clear diction', 'crisp hi-hats', 'runway strut']),
  c("[Pre-Chorus]\nThe road goes ever on and on\nHeels on the gravel and the Shire is gone\n{riser, snare roll}", 8 * B,
    ['rising tension', 'filter sweep', 'breathy female vocal climbing', 'build up']),
  c("[Chorus]\nOne does not simply walk into Mordor\nSo I don't walk simple, I walk\nShoulders back, eyes cold, into Mordor\nEvery mountain is a catwalk", 16 * B,
    ['huge anthemic fashion house chorus', 'confident sung female vocal', 'massive kick and clap', 'epic choir pads', 'catchy hook']),
  c("[Drop]\n{hard runway techno drop, pitched vocal chop 'walk', whispered 'my precious', pounding kick}", 16 * B,
    ['hard dark techno drop', 'pounding kick', 'distorted acid bassline', 'pitched vocal chops', 'mainstage energy']),
  c("[Verse 2]\nDrums in the deep and the bridge was thin\nFire in the dark and the dark came in\nThe wizard in grey said you shall not pass\nFly, you fools, so we flew first class", 16 * B,
    ['driving techno verse', 'tribal war drums', 'deadpan cool female vocal', 'clear diction', 'dark rolling bass']),
  c("[Pre-Chorus]\nA creature called Sméagol is showing the way\nHe calls it his precious, he says it all day\n{riser, snare roll}", 8 * B,
    ['rising tension', 'filter sweep', 'female vocal climbing', 'build up']),
  c("[Chorus]\nOne does not simply walk into Mordor\nSo I don't walk simple, I walk\nShoulders back, eyes cold, into Mordor\nEvery mountain is a catwalk", 16 * B,
    ['huge anthemic fashion house chorus', 'confident sung female vocal', 'massive kick and clap', 'epic choir pads']),
  c("[Bridge]\n{beat drops out, only choir, heartbeat and tin whistle}\nAsh on my lashes, the Eye in the sky\nThe mountain is burning, my throat is dry\nI can't carry it for you\nBut I can carry you", 16 * B,
    ['emotional breakdown', 'tender sung female vocal', 'epic choir', 'tin whistle', 'heartbeat kick', 'huge build at the end']),
  c("[Final Chorus]\nOne does not simply walk into Mordor\nSo I don't walk simple, I walk\nShoulders back, eyes cold, into Mordor\nEvery mountain is a catwalk", 16 * B,
    ['biggest final chorus', 'belted female vocal with ad-libs', 'massive kick and clap', 'epic choir', 'euphoric and triumphant']),
  c("[Drop]\n{final hard techno drop, vocal chop 'walk', choir stabs, biggest energy}", 16 * B,
    ['hard dark techno drop', 'pounding kick', 'acid bassline', 'vocal chops', 'choir stabs', 'euphoric climax']),
  c("[Outro]\n{beat stops, lone tin whistle, wind}\nIt's gone\nIt's done\nWe could have taken the eagles", 6 * B,
    ['quiet outro', 'solo tin whistle', 'deadpan spoken female vocal', 'dry ending', 'fade to silence']),
 ]),
]
