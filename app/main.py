"""
RagaSuno: Carnatic-Western Fusion Prompt Generator
Main Streamlit Application
"""

import streamlit as st
import json
from pathlib import Path
from datetime import datetime
from typing import Optional, List, Dict
import hashlib

# Page configuration
st.set_page_config(
    page_title="RagaSuno | Maayai Prompt Studio",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better mobile experience
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .raga-card {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 1rem;
    }
    .prompt-output {
        background: #1e1e1e;
        color: #d4d4d4;
        padding: 1rem;
        border-radius: 8px;
        font-family: 'Consolas', monospace;
        white-space: pre-wrap;
    }
    .copy-btn {
        margin-top: 0.5rem;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
    }
    .genre-chip {
        display: inline-block;
        padding: 0.3rem 0.8rem;
        margin: 0.2rem;
        border-radius: 20px;
        background: #e0e0e0;
        font-size: 0.85rem;
    }
    /* Mobile responsive */
    @media (max-width: 768px) {
        .main-header { font-size: 1.8rem; }
        .stColumns > div { padding: 0.25rem !important; }
    }
</style>
""", unsafe_allow_html=True)


# ============== Data Loading ==============

@st.cache_data
def load_ragas():
    """Load raga database from JSON"""
    raga_path = Path(__file__).parent.parent / "data" / "ragas" / "priority_ragas.json"
    if raga_path.exists():
        with open(raga_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

@st.cache_data
def load_genres():
    """Load genre configurations from JSON"""
    genre_path = Path(__file__).parent.parent / "data" / "genres.json"
    if genre_path.exists():
        with open(genre_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}


# ============== Session State Initialization ==============

def init_session_state():
    """Initialize session state variables"""
    if 'history' not in st.session_state:
        st.session_state.history = []
    if 'favorites' not in st.session_state:
        st.session_state.favorites = []
    if 'current_prompt' not in st.session_state:
        st.session_state.current_prompt = None
    if 'selected_raga' not in st.session_state:
        st.session_state.selected_raga = None
    if 'selected_genre' not in st.session_state:
        st.session_state.selected_genre = None


# ============== Prompt Generation Engine ==============

def analyze_mood_keywords(text: str) -> List[str]:
    """Extract mood keywords from text"""
    mood_keywords = {
        'happy': ['happy', 'joy', 'celebrate', 'bright', 'uplifting', 'மகிழ்ச்சி'],
        'sad': ['sad', 'sorrow', 'tears', 'pain', 'துக்கம்', 'வலி'],
        'romantic': ['love', 'heart', 'beloved', 'காதல்', 'நேசம்', 'அன்பு'],
        'devotional': ['god', 'divine', 'prayer', 'sacred', 'கடவுள்', 'பக்தி', 'தெய்வம்'],
        'epic': ['victory', 'triumph', 'hero', 'வெற்றி', 'வீரம்'],
        'chill': ['peace', 'calm', 'relax', 'அமைதி', 'நிம்மதி'],
        'dark': ['dark', 'night', 'shadow', 'இருள்', 'நிழல்'],
        'nostalgic': ['memory', 'past', 'remember', 'நினைவு', 'கடந்த'],
        'playful': ['play', 'fun', 'dance', 'விளையாட்டு', 'நடனம்'],
        'intense': ['fire', 'passion', 'fierce', 'தீ', 'வேகம்'],
        'peaceful': ['peace', 'serene', 'gentle', 'அமைதி', 'மென்மை'],
        'majestic': ['king', 'queen', 'royal', 'throne', 'அரசன்', 'அரசி']
    }
    
    text_lower = text.lower()
    detected_moods = []
    
    for mood, keywords in mood_keywords.items():
        for keyword in keywords:
            if keyword in text_lower:
                detected_moods.append(mood)
                break
    
    return detected_moods if detected_moods else ['neutral']


def suggest_ragas(moods: List[str], genres_data: dict, ragas_data: dict) -> List[Dict]:
    """Suggest ragas based on detected moods"""
    mood_mapping = genres_data.get('mood_to_raga_mapping', {})
    suggestions = []
    seen_ragas = set()
    
    for mood in moods:
        raga_names = mood_mapping.get(mood, [])
        for raga_name in raga_names:
            if raga_name not in seen_ragas and raga_name in ragas_data:
                raga_info = ragas_data[raga_name]
                suggestions.append({
                    'name': raga_name,
                    'display_name': raga_info.get('name', raga_name),
                    'tamil_name': raga_info.get('tamil_name', ''),
                    'western_mode': raga_info.get('western_mode', ''),
                    'moods': raga_info.get('moods', []),
                    'matched_mood': mood,
                    'compatible_genres': raga_info.get('compatible_genres', [])
                })
                seen_ragas.add(raga_name)
    
    # If no matches, return top versatile ragas
    if not suggestions:
        for raga_name in ['mohanam', 'kalyani', 'shankarabharanam']:
            if raga_name in ragas_data:
                raga_info = ragas_data[raga_name]
                suggestions.append({
                    'name': raga_name,
                    'display_name': raga_info.get('name', raga_name),
                    'tamil_name': raga_info.get('tamil_name', ''),
                    'western_mode': raga_info.get('western_mode', ''),
                    'moods': raga_info.get('moods', []),
                    'matched_mood': 'versatile',
                    'compatible_genres': raga_info.get('compatible_genres', [])
                })
    
    return suggestions[:5]


def detect_sections(lyrics: str) -> List[Dict]:
    """Detect verse/chorus sections from lyrics"""
    lines = [l.strip() for l in lyrics.strip().split('\n') if l.strip()]
    
    if not lines:
        return []
    
    sections = []
    current_section = []
    section_count = {'verse': 0, 'chorus': 0}
    
    # Simple heuristic: group lines into sections of 2-4 lines
    for i, line in enumerate(lines):
        current_section.append(line)
        
        # Section break conditions
        if len(current_section) >= 4 or i == len(lines) - 1:
            # Alternate between verse and chorus for simplicity
            if section_count['verse'] <= section_count['chorus']:
                section_type = 'verse'
                section_count['verse'] += 1
            else:
                section_type = 'chorus'
                section_count['chorus'] += 1
            
            sections.append({
                'type': section_type,
                'number': section_count[section_type],
                'lines': current_section.copy()
            })
            current_section = []
    
    return sections


def generate_suno_prompt(
    lyrics: str,
    raga_name: str,
    genre_key: str,
    ragas_data: dict,
    genres_data: dict,
    instrument_style: str = "western_only",
    tempo: int = None,
    vocal_style: str = "Tamil female vocals"
) -> Dict:
    """Generate complete Suno prompt with formatted lyrics"""
    
    raga = ragas_data.get(raga_name, {})
    genre = genres_data.get('genres', {}).get(genre_key, {})
    templates = genres_data.get('suno_prompt_templates', {})
    
    # Determine instrument directive
    if instrument_style == "western_only":
        directive = templates.get('western_only_directive', 'Western instruments only')
    elif instrument_style == "fusion":
        directive = templates.get('fusion_directive', 'Carnatic-Western fusion')
    else:
        directive = templates.get('full_carnatic_directive', 'Traditional Carnatic')
    
    # Auto-select tempo if not provided
    if tempo is None:
        bpm_range = genre.get('bpm_range', [90, 120])
        tempo = (bpm_range[0] + bpm_range[1]) // 2
    
    # Build instrument list
    if instrument_style == "western_only":
        instruments = genre.get('western_only_instruments', genre.get('core_instruments', []))
    elif instrument_style == "fusion":
        instruments = genre.get('core_instruments', []) + genre.get('carnatic_instruments', [])[:2]
    else:
        instruments = genre.get('carnatic_instruments', [])
    
    instruments_str = ', '.join(instruments[:6])
    
    # Get performance cues
    perf_cues = genre.get('performance_cues', {})
    
    # Build feel arc from raga moods
    raga_moods = raga.get('moods', ['emotional'])
    if len(raga_moods) >= 2:
        feel_arc = f"{raga_moods[0]}→{raga_moods[-1]}"
    else:
        feel_arc = raga_moods[0] if raga_moods else "emotional"
    
    # Get gamaka hints
    gamaka_hints = templates.get('gamaka_hints', {})
    tags = raga.get('suno_style_hints', [])[:3]
    if 'kampitam' in str(raga.get('gamaka_style', '')).lower():
        tags.append(gamaka_hints.get('kampitam', 'gamaka oscillations'))
    
    # Build meter info
    meter = genre.get('typical_meters', ['4/4'])[0]
    tala_mapping = genre.get('tala_mapping', 'Adi tala feel')
    
    # Generate style prompt
    style_prompt = f"""{directive}
GENRE: {genre.get('name', genre_key)} with Carnatic-rooted melody in {raga.get('name', raga_name)}
FEEL: {feel_arc}
TEMPO: {tempo} BPM
METER: {meter} ({tala_mapping})
INSTR: {instruments_str}
VOCAL: {vocal_style}
TAGS: {', '.join(tags)}"""
    
    # Format lyrics with section tags
    sections = detect_sections(lyrics)
    formatted_lyrics = []
    
    # Add intro
    intro_cue = perf_cues.get('intro', '(soft intro)')
    formatted_lyrics.append(f"[Intro: {intro_cue.strip('()')}]")
    formatted_lyrics.append("")
    
    for section in sections:
        section_type = section['type'].capitalize()
        section_num = section['number']
        cue = perf_cues.get(section['type'], '')
        
        header = f"[{section_type} {section_num}: {cue.strip('()')}]" if cue else f"[{section_type} {section_num}]"
        formatted_lyrics.append(header)
        
        for line in section['lines']:
            formatted_lyrics.append(line)
        
        formatted_lyrics.append("")
    
    # Add outro
    outro_cue = perf_cues.get('outro', '(fade)')
    formatted_lyrics.append(f"[Outro: {outro_cue.strip('()')}]")
    
    lyrics_with_tags = '\n'.join(formatted_lyrics)
    
    # Combine into final prompt
    full_prompt = f"{style_prompt}\n\n{lyrics_with_tags}"
    
    return {
        'style_prompt': style_prompt,
        'lyrics_with_tags': lyrics_with_tags,
        'full_prompt': full_prompt,
        'metadata': {
            'raga': raga_name,
            'raga_display': raga.get('name', raga_name),
            'genre': genre_key,
            'genre_display': genre.get('name', genre_key),
            'tempo': tempo,
            'meter': meter,
            'instrument_style': instrument_style,
            'western_mode': raga.get('western_mode', ''),
            'timestamp': datetime.now().isoformat()
        }
    }


def save_to_history(prompt_data: dict, input_text: str, is_favorite: bool = False):
    """Save generated prompt to history"""
    record = {
        'id': hashlib.md5(f"{input_text}{datetime.now().isoformat()}".encode()).hexdigest()[:12],
        'input_text': input_text[:200],  # Truncate for storage
        'prompt_data': prompt_data,
        'is_favorite': is_favorite,
        'rating': None,
        'notes': '',
        'created_at': datetime.now().isoformat()
    }
    
    st.session_state.history.insert(0, record)
    
    # Keep only last 50 entries
    st.session_state.history = st.session_state.history[:50]
    
    return record['id']


# ============== UI Components ==============

def render_header():
    """Render application header"""
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown('<p class="main-header">🎵 RagaSuno</p>', unsafe_allow_html=True)
        st.markdown('<p class="sub-header">Maayai Prompt Studio | Carnatic-Western Fusion Generator</p>', unsafe_allow_html=True)
    with col2:
        st.markdown(f"**History:** {len(st.session_state.history)} prompts")
        fav_count = len([h for h in st.session_state.history if h.get('is_favorite')])
        st.markdown(f"**Favorites:** {fav_count} ⭐")


def render_input_tab(ragas_data: dict, genres_data: dict):
    """Render the main input tab"""
    
    st.subheader("🎤 Create New Prompt")
    
    # Input type selection
    input_type = st.radio(
        "What do you have?",
        ["Tamil Lyrics", "Mood/Concept", "Both"],
        horizontal=True
    )
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        if input_type in ["Tamil Lyrics", "Both"]:
            lyrics = st.text_area(
                "Enter Tamil Lyrics",
                height=200,
                placeholder="சின்னஞ் சிறு கிளியே - கண்ணம்மா!\nசெல்வக் களஞ்சியமே!\n...",
                help="Paste your Tamil lyrics here. The tool will auto-detect verse/chorus structure."
            )
        else:
            lyrics = ""
        
        if input_type in ["Mood/Concept", "Both"]:
            mood_input = st.text_area(
                "Describe the Mood or Concept",
                height=100,
                placeholder="2 AM drive through empty Phoenix streets, nostalgic but hopeful...",
                help="Describe the feeling, scene, or emotion you want to capture."
            )
        else:
            mood_input = ""
    
    with col2:
        st.markdown("**Quick Settings**")
        
        instrument_style = st.selectbox(
            "Instrument Style",
            ["western_only", "fusion", "carnatic"],
            format_func=lambda x: {
                "western_only": "🎸 Western Only (No Indian instruments)",
                "fusion": "🎻 Fusion (Blend)",
                "carnatic": "🪕 Traditional Carnatic"
            }.get(x, x)
        )
        
        vocal_style = st.selectbox(
            "Vocal Style",
            [
                "Tamil female vocals, airy verses, belted chorus",
                "Tamil male vocals, soulful delivery",
                "Tamil female vocals, classical Carnatic training",
                "Wordless vocals, aaa/ooo layers",
                "Tamil male vocals, rap-style delivery"
            ]
        )
        
        custom_tempo = st.slider("Tempo (BPM)", 60, 160, 90, help="Leave at default; will auto-adjust based on genre")
    
    # Analyze button
    if st.button("🔍 Analyze & Suggest Ragas", type="primary", use_container_width=True):
        combined_text = f"{lyrics} {mood_input}"
        
        if not combined_text.strip():
            st.warning("Please enter lyrics or describe a mood first.")
            return
        
        # Detect moods
        detected_moods = analyze_mood_keywords(combined_text)
        st.session_state.detected_moods = detected_moods
        
        # Suggest ragas
        suggestions = suggest_ragas(detected_moods, genres_data, ragas_data)
        st.session_state.raga_suggestions = suggestions
        st.session_state.input_lyrics = lyrics
        st.session_state.input_mood = mood_input
        st.session_state.instrument_style = instrument_style
        st.session_state.vocal_style = vocal_style
        st.session_state.custom_tempo = custom_tempo
    
    # Show suggestions if available
    if 'raga_suggestions' in st.session_state and st.session_state.raga_suggestions:
        st.markdown("---")
        st.subheader("🎼 Suggested Ragas")
        
        detected = st.session_state.get('detected_moods', [])
        st.info(f"**Detected moods:** {', '.join(detected)}")
        
        for i, suggestion in enumerate(st.session_state.raga_suggestions):
            with st.expander(
                f"**{suggestion['display_name']}** ({suggestion['tamil_name']}) — {suggestion['western_mode']}",
                expanded=(i == 0)
            ):
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.markdown(f"**Moods:** {', '.join(suggestion['moods'][:4])}")
                    st.markdown(f"**Best for genres:** {', '.join(suggestion['compatible_genres'][:4])}")
                    st.markdown(f"*Matched because of:* `{suggestion['matched_mood']}` mood")
                
                with col2:
                    if st.button(f"Select {suggestion['display_name']}", key=f"select_raga_{i}"):
                        st.session_state.selected_raga = suggestion['name']
                        st.rerun()
    
    # Genre selection after raga is selected
    if st.session_state.get('selected_raga'):
        st.markdown("---")
        selected_raga = st.session_state.selected_raga
        raga_info = ragas_data.get(selected_raga, {})
        
        st.success(f"✅ Selected Raga: **{raga_info.get('name', selected_raga)}** ({raga_info.get('western_mode', '')})")
        
        st.subheader("🎸 Select Genre")
        
        compatible_genres = raga_info.get('compatible_genres', [])
        all_genres = list(genres_data.get('genres', {}).keys())
        
        # Show compatible genres first
        genre_options = []
        for g in compatible_genres:
            if g in genres_data.get('genres', {}):
                genre_info = genres_data['genres'][g]
                score = raga_info.get('genre_compatibility_scores', {}).get(g, 0.5)
                genre_options.append((g, genre_info.get('name', g), score, True))
        
        # Add other genres
        for g in all_genres:
            if g not in compatible_genres:
                genre_info = genres_data['genres'][g]
                genre_options.append((g, genre_info.get('name', g), 0.3, False))
        
        # Display as grid
        cols = st.columns(3)
        for i, (key, name, score, is_compatible) in enumerate(genre_options[:9]):
            with cols[i % 3]:
                label = f"{'⭐ ' if is_compatible else ''}{name}"
                if st.button(label, key=f"genre_{key}", use_container_width=True):
                    st.session_state.selected_genre = key
                    st.rerun()
    
    # Generate prompt after genre is selected
    if st.session_state.get('selected_raga') and st.session_state.get('selected_genre'):
        st.markdown("---")
        
        if st.button("🚀 Generate Suno Prompt", type="primary", use_container_width=True):
            lyrics = st.session_state.get('input_lyrics', '')
            
            prompt_data = generate_suno_prompt(
                lyrics=lyrics if lyrics else "Instrumental piece",
                raga_name=st.session_state.selected_raga,
                genre_key=st.session_state.selected_genre,
                ragas_data=ragas_data,
                genres_data=genres_data,
                instrument_style=st.session_state.get('instrument_style', 'western_only'),
                tempo=st.session_state.get('custom_tempo'),
                vocal_style=st.session_state.get('vocal_style', 'Tamil female vocals')
            )
            
            st.session_state.current_prompt = prompt_data
            
            # Auto-save to history
            save_to_history(prompt_data, lyrics or st.session_state.get('input_mood', ''))
    
    # Display generated prompt
    if st.session_state.get('current_prompt'):
        st.markdown("---")
        render_prompt_output(st.session_state.current_prompt)


def render_prompt_output(prompt_data: dict):
    """Render the generated prompt output"""
    
    st.subheader("📋 Generated Suno Prompt")
    
    meta = prompt_data.get('metadata', {})
    
    # Metadata display
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Raga", meta.get('raga_display', ''))
    col2.metric("Genre", meta.get('genre_display', '').split('/')[0])
    col3.metric("Tempo", f"{meta.get('tempo', 90)} BPM")
    col4.metric("Mode", meta.get('western_mode', ''))
    
    # Tabs for different outputs
    tab1, tab2, tab3 = st.tabs(["📝 Full Prompt", "🎨 Style Only", "🎤 Lyrics Only"])
    
    with tab1:
        st.code(prompt_data.get('full_prompt', ''), language=None)
        if st.button("📋 Copy Full Prompt", key="copy_full"):
            st.toast("Copied to clipboard! (Use Ctrl+C on the text above)")
    
    with tab2:
        st.code(prompt_data.get('style_prompt', ''), language=None)
        if st.button("📋 Copy Style Prompt", key="copy_style"):
            st.toast("Copied to clipboard! (Use Ctrl+C on the text above)")
    
    with tab3:
        st.code(prompt_data.get('lyrics_with_tags', ''), language=None)
        if st.button("📋 Copy Lyrics", key="copy_lyrics"):
            st.toast("Copied to clipboard! (Use Ctrl+C on the text above)")
    
    # Actions
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("⭐ Add to Favorites", use_container_width=True):
            if st.session_state.history:
                st.session_state.history[0]['is_favorite'] = True
                st.success("Added to favorites!")
    
    with col2:
        if st.button("🔄 Generate Another", use_container_width=True):
            st.session_state.selected_raga = None
            st.session_state.selected_genre = None
            st.session_state.current_prompt = None
            st.rerun()
    
    with col3:
        if st.button("📚 View History", use_container_width=True):
            st.session_state.active_tab = "history"
            st.rerun()


def render_history_tab():
    """Render the history tab"""
    
    st.subheader("📚 Prompt History")
    
    if not st.session_state.history:
        st.info("No prompts generated yet. Create your first prompt in the 'Create' tab!")
        return
    
    # Filters
    col1, col2 = st.columns([1, 1])
    with col1:
        show_favorites = st.checkbox("⭐ Favorites only")
    with col2:
        search_term = st.text_input("🔍 Search", placeholder="Search by raga, genre...")
    
    # Filter history
    filtered = st.session_state.history
    
    if show_favorites:
        filtered = [h for h in filtered if h.get('is_favorite')]
    
    if search_term:
        search_lower = search_term.lower()
        filtered = [
            h for h in filtered 
            if search_lower in str(h.get('prompt_data', {}).get('metadata', {})).lower()
            or search_lower in h.get('input_text', '').lower()
        ]
    
    st.markdown(f"**Showing {len(filtered)} of {len(st.session_state.history)} prompts**")
    
    # Display history items
    for i, record in enumerate(filtered):
        meta = record.get('prompt_data', {}).get('metadata', {})
        
        with st.expander(
            f"{'⭐ ' if record.get('is_favorite') else ''}"
            f"**{meta.get('raga_display', 'Unknown')}** × {meta.get('genre_display', 'Unknown').split('/')[0]} "
            f"— {record.get('created_at', '')[:10]}"
        ):
            col1, col2 = st.columns([3, 1])
            
            with col1:
                st.text(record.get('input_text', '')[:100] + "...")
                st.code(record.get('prompt_data', {}).get('style_prompt', ''), language=None)
            
            with col2:
                if st.button("📋 Copy", key=f"copy_hist_{i}"):
                    st.toast("Use Ctrl+C on the text")
                
                if st.button("🔄 Remix", key=f"remix_{i}"):
                    st.session_state.selected_raga = meta.get('raga')
                    st.session_state.current_prompt = record.get('prompt_data')
                    st.rerun()
                
                fav_label = "💔 Unfavorite" if record.get('is_favorite') else "⭐ Favorite"
                if st.button(fav_label, key=f"fav_{i}"):
                    record['is_favorite'] = not record.get('is_favorite', False)
                    st.rerun()


def render_raga_explorer(ragas_data: dict, genres_data: dict):
    """Render the raga explorer tab"""
    
    st.subheader("🎼 Raga Explorer")
    
    # Search/filter
    col1, col2 = st.columns([2, 1])
    
    with col1:
        search = st.text_input("Search ragas", placeholder="Type raga name or mood...")
    
    with col2:
        mood_filter = st.selectbox(
            "Filter by mood",
            ["All"] + list(genres_data.get('mood_to_raga_mapping', {}).keys())
        )
    
    # Filter ragas
    filtered_ragas = ragas_data.items()
    
    if search:
        search_lower = search.lower()
        filtered_ragas = [
            (k, v) for k, v in filtered_ragas
            if search_lower in k.lower() 
            or search_lower in v.get('name', '').lower()
            or search_lower in v.get('tamil_name', '').lower()
            or search_lower in v.get('western_mode', '').lower()
            or any(search_lower in m for m in v.get('moods', []))
        ]
    
    if mood_filter != "All":
        mood_ragas = genres_data.get('mood_to_raga_mapping', {}).get(mood_filter, [])
        filtered_ragas = [(k, v) for k, v in filtered_ragas if k in mood_ragas]
    
    # Display ragas
    for raga_key, raga in filtered_ragas:
        with st.expander(f"**{raga.get('name', raga_key)}** ({raga.get('tamil_name', '')}) — {raga.get('western_mode', '')}"):
            col1, col2 = st.columns([2, 1])
            
            with col1:
                if raga.get('melakarta'):
                    st.markdown(f"**Melakarta:** {raga['melakarta']}")
                elif raga.get('parent_melakarta'):
                    st.markdown(f"**Janya of Melakarta:** {raga['parent_melakarta']}")
                
                st.markdown(f"**Arohanam:** {' '.join(raga.get('arohanam', []))}")
                st.markdown(f"**Avarohanam:** {' '.join(raga.get('avarohanam', []))}")
                
                western = raga.get('western_notes', {}).get('C', [])
                if western:
                    st.markdown(f"**Western (C):** {' '.join(western)}")
                
                st.markdown(f"**Moods:** {', '.join(raga.get('moods', []))}")
                st.markdown(f"**Time:** {raga.get('time_of_day', 'Any')}")
            
            with col2:
                st.markdown("**Compatible Genres:**")
                for genre in raga.get('compatible_genres', [])[:5]:
                    score = raga.get('genre_compatibility_scores', {}).get(genre, 0)
                    st.progress(score, text=f"{genre}: {int(score*100)}%")
                
                if st.button(f"Use {raga.get('name', raga_key)}", key=f"use_{raga_key}"):
                    st.session_state.selected_raga = raga_key
                    st.rerun()


# ============== Main Application ==============

def main():
    """Main application entry point"""
    
    # Initialize
    init_session_state()
    ragas_data = load_ragas()
    genres_data = load_genres()
    
    # Header
    render_header()
    
    # Main tabs
    tab1, tab2, tab3 = st.tabs(["🎤 Create", "📚 History", "🎼 Raga Explorer"])
    
    with tab1:
        render_input_tab(ragas_data, genres_data)
    
    with tab2:
        render_history_tab()
    
    with tab3:
        render_raga_explorer(ragas_data, genres_data)
    
    # Footer
    st.markdown("---")
    st.markdown(
        "<center><small>RagaSuno | Maayai Prompt Studio | Built for Tamil Fusion Music Creation</small></center>",
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
