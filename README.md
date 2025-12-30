# 🎵 RagaSuno | Maayai Prompt Studio

**Carnatic-Western Fusion Prompt Generator for Suno AI**

Transform Tamil lyrics, moods, or creative concepts into production-ready Suno AI prompts using deep Carnatic raga knowledge mapped to Western genres.

![RagaSuno Demo](https://via.placeholder.com/800x400?text=RagaSuno+Demo)

## Features

- **🎤 Lyrics → Prompt**: Paste Tamil lyrics, auto-detect structure, get Suno-ready output
- **🎭 Mood → Raga**: Describe a feeling, get intelligent raga recommendations
- **🎼 15 Priority Ragas**: Kalyani, Mohanam, Keeravani, and more with full metadata
- **🎸 14 Genre Templates**: Pop, Rock, Lo-Fi, Film Score, Jazz, and more
- **📚 History & Favorites**: Track what works, reuse successful prompts
- **📱 Mobile-Friendly**: Works great on phone browsers

## Quick Start

### Local Development

```bash
# Clone the repository
git clone https://github.com/yourusername/ragasuno.git
cd ragasuno

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app/main.py
```

Open http://localhost:8501 in your browser.

### Deploy to Streamlit Cloud (FREE)

1. Fork this repository
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub account
4. Select your forked repo
5. Set main file: `app/main.py`
6. Deploy!

## How It Works

```
┌─────────────┐    ┌──────────────┐    ┌─────────────┐    ┌─────────────┐
│ Tamil Lyrics│───▶│ Mood Analysis│───▶│ Raga Match  │───▶│ Suno Prompt │
│ or Mood     │    │ & Detection  │    │ + Genre     │    │ Generation  │
└─────────────┘    └──────────────┘    └─────────────┘    └─────────────┘
```

1. **Input**: Tamil lyrics, mood description, or both
2. **Analyze**: Detect emotional keywords, suggest compatible ragas
3. **Configure**: Select raga, genre, instrument style, tempo
4. **Generate**: Get formatted Suno prompt with section tags

## Supported Ragas

| Raga | Western Mode | Best For |
|------|--------------|----------|
| Kalyani | Lydian | Cinematic, devotional, majestic |
| Shankarabharanam | Major/Ionian | Pop, uplifting, universal |
| Mohanam | Major Pentatonic | Catchy hooks, pop, rock |
| Keeravani | Harmonic Minor | Dark, epic, cinematic |
| Kharaharapriya | Dorian | Jazz, R&B, soulful |
| Hindolam | Minor Pentatonic | Lo-fi, chill, ambient |
| + 9 more... | | |

## Supported Genres

Pop • Cinematic Pop • Rock • EDM • Hip-Hop/Trap • Jazz • Lo-Fi • Downtempo • Folk • Devotional • Film Score • Neo-Classical • Future Bass • Alt-R&B

## Example Output

**Input:**
```
Lyrics: யாது மாகி நின்றாய் காளி எங்கும் நீ நிறைந்தாய்
Mood: Devotional, powerful
```

**Generated Prompt:**
```
STYLE: Western instruments only; no Indian classical instruments
GENRE: Cinematic pop ballad with Carnatic-rooted melody in Mohana
FEEL: contemplative→powerful
TEMPO: 76 BPM
METER: 4/4 (Adi tala feel)
INSTR: felt piano, cello ensemble, analog pads, cinematic toms
VOCAL: Tamil female vocals, airy verses, belted chorus
TAGS: pentatonic purity, slow builds, reverb-heavy

[Intro: soft intro]

[Verse 1: intimate, sparse]
யாது மாகி நின்றாய், காளி
எங்கும் நீ நிறைந்தாய்

[Chorus 1: belted, big toms]
தீது நன்மை யெல்லாம், நின்றன் 
செயல்க ளன்றி யில்லை

[Outro: soft reprise]
```

## Project Structure

```
ragasuno/
├── app/
│   └── main.py              # Streamlit application
├── data/
│   ├── ragas/
│   │   └── priority_ragas.json
│   └── genres.json
├── .streamlit/
│   └── config.toml          # Streamlit config
├── requirements.txt
├── Dockerfile               # For Cloud Run deployment
├── DEPLOYMENT.md            # Deployment guide
└── README.md
```

## Roadmap

- [x] Core prompt generator
- [x] 15 priority ragas database
- [x] 14 genre templates
- [x] Streamlit UI
- [x] History & favorites (session-based)
- [ ] Persistent database (Supabase/Google Sheets)
- [ ] Complete 72 Melakarta ragas
- [ ] Lyric sentiment analysis (NLP)
- [ ] User accounts
- [ ] Prompt success tracking

## Built For

This tool was built for Tamil fusion music creation, specifically for:
- AI-generated Tamil songs using Suno AI
- Carnatic-Western fusion compositions
- Bharathiar poetry reimagined with modern production
- Maayai Music Studio productions

## License

MIT License - Feel free to use, modify, and share!

## Acknowledgments

- Carnatic music theory references
- Suno AI prompt engineering community
- Ilayaraja and AR Rahman for fusion inspiration

---

**Made with ❤️ for Tamil music creation**
