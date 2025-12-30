# RagaSuno: Carnatic-Western Fusion Prompt Generator

## Project Overview

**Name:** RagaSuno (or "Maayai Prompt Studio" to align with your music studio branding)

**Purpose:** An intelligent workflow automation tool that transforms Tamil lyrics, moods, or creative concepts into production-ready Suno AI prompts, leveraging deep Carnatic raga knowledge with Western genre mapping.

**Target User:** Vamsi (and potentially other Tamil fusion music creators)

---

## Requirements Checklist

### Core Functional Requirements

#### 1. Input Processing
- [ ] Accept Tamil lyrics (Unicode support)
- [ ] Accept mood/emotion descriptions
- [ ] Accept theme/concept briefs
- [ ] Accept reference to existing songs/ragas
- [ ] Support mixed input (lyrics + mood guidance)
- [ ] Parse and analyze lyric structure (verse/chorus/bridge detection)

#### 2. Raga Intelligence Engine
- [ ] Complete 72 Melakarta raga database with:
  - Arohanam/Avarohanam (ascending/descending patterns)
  - Western modal equivalents
  - Characteristic phrases (prayogas)
  - Mood associations (rasa)
  - Time-of-day associations
  - Gamaka specifications
  - Genre compatibility scores
- [ ] Janya (derived) raga mappings
- [ ] Raga-to-Western-mode translation
- [ ] Mood-to-raga recommendation engine
- [ ] Lyric sentiment analysis → raga suggestion

#### 3. Genre Mapping System
Based on your research documents:

| Western Genre | Compatible Ragas | Western Mode | Key Characteristics |
|---------------|------------------|--------------|---------------------|
| Pop/Synth-Pop/Indie | Shankarabharanam, Mohanam, Kalyani, Hamsadhwani | Major, Lydian, Major Pentatonic | Clear hooks, stable harmony |
| Rock/Pop-Rock | Mohanam, Keeravani, Natabhairavi, Kharaharapriya | Pentatonic, Harmonic Minor, Aeolian, Dorian | Riffs, modal vamps, tension-release |
| EDM/House/Trance | Mohanam, Shankarabharanam, Keeravani, Hindolam | Major, Pentatonic, Harmonic Minor | Loopable motifs, build-drops |
| Hip-Hop/Trap/R&B | Natabhairavi, Keeravani, Kharaharapriya, Hindolam | Natural Minor, Harmonic Minor, Dorian | Strong grooves, mood-driven |
| Jazz/Jazz-Fusion | Kalyani, Kharaharapriya, Keeravani, Shankarabharanam | Lydian, Dorian, Harmonic Minor, Ionian | Complex harmony, improvisation |
| Film Score/Orchestral | Kalyani, Shankarabharanam, Keeravani, Mayamalavagowla | Various | Big emotional palette |
| Lo-Fi/Chill/Ambient | Hindolam, Kharaharapriya, Natabhairavi, Mohanam | Minor Pentatonic, Dorian, Aeolian | Mood, texture, repetition |
| Folk/Acoustic | Mohanam, Shankarabharanam, Hamsadhwani, Kharaharapriya | Pentatonic, Major | Acoustic texture, strong melodies |
| Devotional/Bhajan | Hamsadhwani, Kalyani, Shankarabharanam, Mayamalavagowla | Various | Spiritual, congregational |
| Neo-Classical | Shankarabharanam, Kalyani, Keeravani, Mayamalavagowla | Major, Lydian, Harmonic Minor | Concert works, chamber music |

#### 4. Suno Prompt Generation Engine

Based on your Suno_Prompt_generator.pdf research:

**Prompt Structure Template:**
```
STYLE: [Western instruments directive] 
GENRE: [Genre + Carnatic-rooted melody in {Raga}]
FEEL: [Emotional arc, e.g., intimate→triumphant]
TEMPO: [BPM]
METER: [Time signature + tala mapping]
INSTR: [Instrument list]
VOCAL: [Vocal style directive]
TAGS: [Gamaka hints, ornament cues]
[Section structure with performance cues]
```

**Required Prompt Components:**
- [ ] One-line directive for instrument constraints
- [ ] Genre/mood/BPM/meter specification
- [ ] Raga/tala notes
- [ ] Section labels: [Intro], [Verse], [Chorus], [Bridge], [Outro]
- [ ] Performance cues: (airy), (belted), (instrumental swell), (drop)
- [ ] Tala-to-meter mapping (Adi tala → 4/4, Misra Chapu → 7/8)

**Emotive Instrumentation Palette:**
- Piano arpeggios, felt-piano swells, reverse-reverb tails
- Low strings (cellos/basses), synth-string pads
- Clean/overdriven electric guitars with volume-pedal swells
- Analog synth pads, breathy vocal-pad textures
- Cinematic toms, cymbal swells, modern drums/808s

#### 5. Lyric Formatting for Suno
- [ ] Insert section tags above verses
- [ ] Add instrumental cues in brackets
- [ ] Mark pauses, builds, drops
- [ ] Specify vocal delivery per section
- [ ] Handle Tamil Unicode characters properly

#### 6. History & Favorites System
- [ ] Store all generated prompts with metadata:
  - Input (lyrics/mood/concept)
  - Generated prompt
  - Timestamp
  - Raga used
  - Genre selected
  - User rating (1-5 stars)
  - Favorite flag
  - Notes/comments
  - Suno output link (optional)
- [ ] Search history by raga, genre, mood, date
- [ ] Export favorites as prompt library
- [ ] Reuse/remix previous prompts
- [ ] Track which prompts produced best Suno results

---

## Data Models

### Raga Model
```python
@dataclass
class Raga:
    name: str                      # e.g., "Kalyani"
    melakarta: Optional[int]       # e.g., 65 (None for janya ragas)
    parent_melakarta: Optional[int] # For janya ragas
    arohanam: List[str]            # ["S", "R2", "G3", "M2", "P", "D2", "N3", "S'"]
    avarohanam: List[str]          # ["S'", "N3", "D2", "P", "M2", "G3", "R2", "S"]
    western_notes: Dict[str, List[str]]  # {"C": ["C", "D", "E", "F#", "G", "A", "B"]}
    western_mode: str              # "Lydian"
    vadi: str                      # Primary note "P"
    samvadi: str                   # Secondary note "R2"
    characteristic_phrases: List[str]
    avoid_phrases: List[str]
    gamaka_notes: List[str]
    moods: List[str]               # ["devotional", "majestic", "celebratory"]
    time_of_day: str               # "evening"
    compatible_genres: List[str]
    genre_compatibility_scores: Dict[str, float]  # {"pop": 0.9, "rock": 0.7}
```

### Genre Model
```python
@dataclass
class Genre:
    name: str
    sub_genres: List[str]
    bpm_range: Tuple[int, int]
    typical_meters: List[str]
    core_instruments: List[str]
    carnatic_instruments: List[str]  # For fusion
    compatible_ragas: List[str]
    mood_keywords: List[str]
    suno_style_tags: List[str]
```

### Prompt History Model
```python
@dataclass
class PromptRecord:
    id: str
    created_at: datetime
    updated_at: datetime
    
    # Input
    input_type: str  # "lyrics", "mood", "concept", "mixed"
    input_text: str
    input_language: str  # "tamil", "english", "mixed"
    
    # Generation Parameters
    selected_raga: str
    selected_genre: str
    tempo_bpm: int
    meter: str
    instrument_style: str  # "carnatic", "western_only", "fusion"
    
    # Output
    generated_prompt: str
    lyrics_with_tags: str
    
    # User Feedback
    rating: Optional[int]  # 1-5
    is_favorite: bool
    notes: str
    suno_output_url: Optional[str]
    tags: List[str]
```

---

## Application Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                        RagaSuno Application                          │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  ┌─────────────┐   ┌─────────────┐   ┌─────────────┐                │
│  │   Web UI    │   │   CLI Tool  │   │   API       │                │
│  │ (Streamlit) │   │  (Click)    │   │  (FastAPI)  │                │
│  └──────┬──────┘   └──────┬──────┘   └──────┬──────┘                │
│         │                 │                 │                        │
│         └─────────────────┼─────────────────┘                        │
│                           │                                          │
│                           ▼                                          │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │                    Core Engine                                  │ │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │ │
│  │  │ Lyric Parser │  │ Mood Analyzer│  │ Raga Matcher │          │ │
│  │  │ & Sentiment  │  │ (NLP-based)  │  │ & Recommender│          │ │
│  │  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘          │ │
│  │         │                 │                 │                   │ │
│  │         └─────────────────┼─────────────────┘                   │ │
│  │                           ▼                                     │ │
│  │  ┌────────────────────────────────────────────────────────────┐│ │
│  │  │              Suno Prompt Generator                         ││ │
│  │  │  • Section tagging    • Performance cues                   ││ │
│  │  │  • Instrument mapping • Tala-to-meter conversion           ││ │
│  │  │  • Gamaka hints       • BPM recommendation                 ││ │
│  │  └────────────────────────────────────────────────────────────┘│ │
│  └────────────────────────────────────────────────────────────────┘ │
│                           │                                          │
│                           ▼                                          │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │                    Data Layer                                   │ │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │ │
│  │  │ Raga Database│  │ Genre Config │  │ Prompt History│         │ │
│  │  │   (JSON)     │  │   (JSON)     │  │  (SQLite)    │          │ │
│  │  └──────────────┘  └──────────────┘  └──────────────┘          │ │
│  └────────────────────────────────────────────────────────────────┘ │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

---

## User Workflows

### Workflow 1: Lyrics → Prompt
```
1. User pastes Tamil lyrics
2. System detects verse/chorus structure
3. System analyzes sentiment/mood
4. System suggests 3-5 compatible ragas with reasoning
5. User selects raga (or accepts recommendation)
6. User selects genre from compatible list
7. System generates:
   - Suno style prompt
   - Lyrics with section tags and cues
8. User copies to Suno
9. User returns to rate and save favorite
```

### Workflow 2: Mood/Concept → Prompt
```
1. User describes mood: "2 AM drive through empty Phoenix streets, nostalgic"
2. System maps mood to raga characteristics:
   - Night time → certain ragas
   - Nostalgic → melancholic ragas
   - Urban/modern → certain genres
3. System suggests ragas: Keeravani, Natabhairavi, Hindolam
4. System suggests genres: Lo-fi, Downtempo, Trip-hop
5. User refines selection
6. System generates instrumental prompt (no lyrics)
7. User saves to favorites for future lyric compositions
```

### Workflow 3: Remix Favorite
```
1. User browses favorites
2. Selects a previous prompt that worked well
3. Modifies: "Same but in different raga" or "Same raga but rock instead of pop"
4. System generates variation
5. Links new prompt to original as "variant"
```

---

## UI Screens (Streamlit)

### Screen 1: Home / New Prompt
- Large text area for lyrics input
- Mood selector (emotion wheel or tags)
- Quick genre buttons
- "Analyze & Generate" button

### Screen 2: Raga Selection
- Recommended ragas with compatibility scores
- Raga details panel (arohanam, mood, Western equivalent)
- Audio preview of raga scale (optional, using MIDI)
- "Why this raga?" explanation

### Screen 3: Genre & Style Configuration
- Genre grid with icons
- BPM slider (with genre-appropriate defaults)
- Meter selector (4/4, 7/8, 6/8)
- Instrument style toggle (Carnatic / Western Only / Fusion)
- Vocal style dropdown

### Screen 4: Prompt Output
- Generated Suno style prompt (copyable)
- Formatted lyrics with tags (copyable)
- Combined prompt (ready to paste)
- Save to history / Mark as favorite

### Screen 5: History & Favorites
- Searchable/filterable list
- Filter by: raga, genre, rating, date, favorites only
- Quick actions: Copy, Remix, Delete
- Export selected as JSON/Markdown

### Screen 6: Raga Explorer (Reference)
- Browse all 72 Melakarta ragas
- Search by mood, genre, Western mode
- Detailed raga pages with:
  - Scale visualization
  - Characteristic phrases
  - Famous songs using this raga
  - Genre compatibility chart

---

## Technical Stack

### Backend
- **Language:** Python 3.11+
- **Web Framework:** FastAPI (for API) + Streamlit (for UI)
- **Database:** SQLite (local) with SQLAlchemy ORM
- **NLP:** spaCy or TextBlob for sentiment analysis
- **MIDI Generation:** mido or pretty_midi (for scale previews)

### Data Storage
- **Raga Database:** JSON file (version controlled)
- **Genre Config:** JSON file
- **Prompt History:** SQLite database
- **User Preferences:** JSON file

### File Structure
```
ragasuno/
├── app/
│   ├── __init__.py
│   ├── main.py                 # Streamlit app entry
│   ├── api.py                  # FastAPI endpoints (optional)
│   └── cli.py                  # CLI interface
├── core/
│   ├── __init__.py
│   ├── raga.py                 # Raga class and operations
│   ├── genre.py                # Genre definitions
│   ├── analyzer.py             # Lyric/mood analysis
│   ├── prompt_generator.py     # Suno prompt generation
│   └── midi_generator.py       # Scale preview generation
├── data/
│   ├── ragas/
│   │   ├── melakarta.json      # 72 parent ragas
│   │   └── janya.json          # Derived ragas
│   ├── genres.json             # Genre definitions
│   └── templates/              # Prompt templates
│       ├── cinematic_pop.txt
│       ├── alt_rock.txt
│       └── ...
├── db/
│   ├── models.py               # SQLAlchemy models
│   ├── database.py             # DB connection
│   └── ragasuno.db             # SQLite database
├── tests/
│   └── ...
├── requirements.txt
└── README.md
```

---

## Priority Raga Database (Phase 1)

Based on your usage patterns, prioritize these 15 ragas:

| Raga | Melakarta | Your Use Cases | Primary Genres |
|------|-----------|----------------|----------------|
| Kalyani | 65 | Birthday songs, Tamil anthem, Bharathiar | Pop, Jazz, Film Score |
| Shankarabharanam | 29 | Celebratory, uplifting | Pop, Rock, Classical |
| Mohana | Janya | Hooks, riffs, simple melodies | Pop, Rock, EDM, Folk |
| Keeravani | 21 | Dark, epic, cinematic | Rock, Jazz, Film Score |
| Kamavardhini | 51 | Ilayaraja-style technical pieces | Classical, Film Score |
| Nattai | 36 | Thiruvembavai, morning devotional | Devotional, Classical |
| Kharaharapriya | 22 | Dorian feel, jazzy | Jazz, Rock, R&B |
| Natabhairavi | 36 | Natural minor, melancholic | Rock, Lo-fi, R&B |
| Hamsadhwani | Janya | Bright, anthemic | Pop, Devotional |
| Hindolam | Janya | Minor pentatonic, chill | Lo-fi, Ambient, R&B |
| Bhairavi | Hindustani | Devotional, morning | Devotional, Classical |
| Mayamalavagowla | 15 | Foundational, serious | Classical, Film Score |
| Todi | 8 | Meditative, serious | Classical, Ambient |
| Charukesi | 26 | Emotive alt-rock | Rock, Pop |
| Reetigowla | Janya | Alt-R&B | R&B, Jazz |

---

## Sample Generated Outputs

### Example 1: Tamil Devotional → Cinematic Pop

**Input:**
```
Lyrics: யாது மாகி நின்றாய் காளி எங்கும் நீ நிறைந்தாய்
Mood: Devotional, powerful, transcendent
```

**Generated Prompt:**
```
STYLE: Western instruments only; no Indian classical instruments (no veena, 
mridangam, tabla, bansuri). 
GENRE: Cinematic pop ballad with Carnatic-rooted melody in Mohana
FEEL: contemplative→powerful→transcendent
TEMPO: 76 BPM
METER: 4/4 (Adi tala feel)
INSTR: felt piano, cello ensemble, analog pads, cinematic toms, ethereal synths
VOCAL: Tamil female, airy verses → belted chorus, gamaka-like slides
TAGS: pentatonic purity, slow builds, reverb-heavy

[Intro: Piano hush, cello drone, 8 bars]

[Verse 1: Contemplative, sparse]
யாது மாகி நின்றாய், காளி
எங்கும் நீ நிறைந்தாய்

[Build: Strings swell, drums enter]

[Chorus: Belted, powerful]
தீது நன்மை யெல்லாம், நின்றன் 
செயல்க ளன்றி யில்லை

[Instrumental: Pad bloom, 4 bars]

[Outro: Soft reprise, fade]
```

### Example 2: Mood → Instrumental Prompt

**Input:**
```
Mood: "2 AM drive through empty Phoenix streets, nostalgic but hopeful"
Genre preference: Lo-fi / Downtempo
```

**Generated Prompt:**
```
STYLE: Western instruments only; no Indian classical instruments.
GENRE: Downtempo lo-fi with Carnatic-rooted melody in Kharaharapriya
FEEL: nostalgic→introspective→gently hopeful
TEMPO: 72 BPM
METER: 4/4
INSTR: dusty Rhodes, tape-warped pad, muted bass, vinyl crackle, 
       soft brushed drums, distant guitar swells
VOCAL: wordless humming, close-mic, intimate
TAGS: Dorian color, micro-slides, late-night mood, desert atmosphere

[Intro: Vinyl noise, Rhodes chord, 4 bars]

[Section A: Main theme, minimal]
(instrumental, Rhodes lead with Dorian phrases)

[Section B: Add bass, drums enter softly]
(instrumental, melody develops)

[Bridge: Breakdown, pad only]
(atmospheric, tension)

[Section A reprise: Fuller arrangement]
(instrumental, hopeful lift)

[Outro: Fade with vinyl crackle]
```

---

## Development Phases

### Phase 1: Core Engine (Weekend 1)
- [ ] Raga database (15 priority ragas)
- [ ] Genre configuration
- [ ] Basic prompt generator
- [ ] CLI interface
- [ ] SQLite history storage

### Phase 2: Web Interface (Weekend 2)
- [ ] Streamlit UI
- [ ] Raga selector with recommendations
- [ ] Genre picker
- [ ] History browser
- [ ] Favorites system

### Phase 3: Intelligence (Weekend 3)
- [ ] Lyric sentiment analysis
- [ ] Automatic raga suggestion
- [ ] Section detection (verse/chorus)
- [ ] Mood-to-raga mapping

### Phase 4: Enhancements (Ongoing)
- [ ] MIDI scale preview
- [ ] Complete 72 Melakarta database
- [ ] Janya raga expansion
- [ ] Export/import prompt libraries
- [ ] Suno output URL tracking
- [ ] Success rate analytics

---

## Success Metrics

1. **Prompt Quality:** % of generated prompts rated 4+ stars
2. **Reuse Rate:** How often favorites are remixed
3. **Time Saved:** Estimated time vs. manual prompt crafting
4. **Suno Success:** Correlation between prompts and good Suno outputs

---

## Open Questions for Vamsi

1. **Preferred UI:** Streamlit web app, CLI, or both?
2. **Deployment:** Local only, or cloud-hosted for mobile access?
3. **MIDI Preview:** Worth the complexity, or skip for v1?
4. **Multi-language:** Tamil-only lyrics, or support for Sanskrit/Hindi too?
5. **Collaboration:** Solo tool, or future Thinnai community sharing?

---

*Document created: December 29, 2025*
*Based on research from: Suno_Prompt_generator.pdf, Music_Genres_and_Raga_List.pdf, Juxtapose_Music.pdf, Music_Research_1.pdf, Raga_Match.pdf*
