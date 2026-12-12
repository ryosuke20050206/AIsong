import streamlit as st

# ==========================================
# AI 作詞・作曲支援システム
# APIを使用せず、ChatGPT・Sunoとは手動で連携する版
# ==========================================

st.set_page_config(
    page_title="AI 作詞・作曲支援システム",
    page_icon="🎵",
    layout="wide"
)

st.title("🎵 AI 作詞・作曲支援システム")
st.write(
    "物語や感情から歌詞を作成し、その歌詞と音楽の希望条件をもとに、"
    "Suno用の楽曲生成プロンプトを作成するシステムです。"
)

st.caption(
    "使い方：①条件を入力して歌詞プロンプトを作成 "
    "→ ②ChatGPTで歌詞を生成して貼り付け "
    "→ ③Suno用プロンプトを作成 "
    "→ ④Sunoで楽曲を生成し、結果を記録します。"
)

# 入力内容や生成結果を画面更新後も保持
if "lyrics_prompt" not in st.session_state:
    st.session_state["lyrics_prompt"] = ""
if "lyrics" not in st.session_state:
    st.session_state["lyrics"] = ""
if "suno_prompt" not in st.session_state:
    st.session_state["suno_prompt"] = ""

# ==========================================
# 1. 歌詞生成プロンプトの希望条件入力
# ==========================================

st.header("1. 歌詞生成プロンプトの希望条件入力")

with st.container(border=True):
    story = st.text_area(
        "物語・テーマ",
        placeholder="例：仲間を失った主人公が、最後の戦いに挑む物語",
        height=100
    )

    emotions = st.multiselect(
        "表現したい感情",
        ["希望", "決意", "喜び", "悲しみ", "恐怖", "怒り", "絶望", "孤独", "愛情", "狂気"]
    )

    emotion_flow = st.text_input(
        "感情の移り変わり",
        placeholder="例：恐怖から決意へ変化し、最後は希望を抱く"
    )

    action = st.text_area(
        "登場人物の行動",
        placeholder="例：敵から逃げる、仲間を守るために立ち向かう",
        height=80
    )

    scene = st.text_area(
        "場面・状況",
        placeholder="例：崩壊した城で、主人公が最後の敵と対峙する",
        height=80
    )

    language = st.selectbox(
        "歌詞の言語",
        ["日本語", "英語", "日英混合"]
    )

    structure_options = [
        "Intro", "Verse", "Pre-Chorus", "Chorus",
        "Bridge", "Outro"
    ]
    structure = st.multiselect(
        "歌詞の構成",
        structure_options,
        default=["Intro", "Verse", "Pre-Chorus", "Chorus", "Outro"]
    )

    create_lyrics_prompt = st.button(
        "歌詞生成プロンプトを作成",
        type="primary",
        key="create_lyrics_prompt"
    )

if create_lyrics_prompt:
    if not story.strip():
        st.warning("「物語・テーマ」を入力してください。")
    else:
        prompt = f"""あなたは作詞を専門とするAIです。
以下の条件に基づき、物語性のある歌詞を作成してください。

【物語・テーマ】
{story}

【表現したい感情】
{", ".join(emotions) if emotions else "指定なし"}

【感情の移り変わり】
{emotion_flow if emotion_flow.strip() else "指定なし"}

【登場人物の行動】
{action if action.strip() else "指定なし"}

【場面・状況】
{scene if scene.strip() else "指定なし"}

【歌詞の言語】
{language}

【歌詞の構成】
{", ".join(structure) if structure else "自由に構成"}

【歌詞の長さに関する条件】
・指定された曲の長さに収まるように歌詞の分量を調整すること
・歌詞の構成や展開に合わせて、各セクションの分量を調整すること
・指定された時間は目安として扱うこと

【作詞時の条件】
・物語と登場人物の行動に一貫性を持たせる
・指定された感情の変化を歌詞に反映する
・各セクションの役割を意識する
・歌いやすく、自然な表現にする
・各セクションに見出しを付ける
・楽曲ジャンルやボーカルの指定は、後段の音楽生成条件で扱う

以上の条件に基づき、一括でコピーしやすいように歌詞を作成してください。"""
        st.session_state["lyrics_prompt"] = prompt

if st.session_state["lyrics_prompt"]:
    st.subheader("作成された歌詞生成プロンプト")
    st.code(st.session_state["lyrics_prompt"], language="text")
    st.link_button("ChatGPTを開く", "https://chatgpt.com/")
    st.caption("プロンプト右上のコピーアイコンでコピーし、ChatGPTに貼り付けてください。")

# ==========================================
# 2. Suno専用メロディー生成プロンプトの希望条件入力
# ==========================================

st.header("2. Suno専用メロディー生成プロンプトの希望条件入力")

with st.container(border=True):
    genre = st.selectbox(
        "音楽ジャンル",
        ["ロック", "ポップス", "バラード", "メタル", "EDM", "オーケストラ", "ファンタジー系", "その他"]
    )

    vocal = st.selectbox(
        "ボーカル",
        ["男性", "女性", "男女混合", "指定なし"]
    )

    music_style = st.text_area(
        "楽曲の雰囲気・演奏の特徴",
        placeholder="例：重厚なギターリフ、力強いドラム、静かな部分から壮大に展開する",
        height=90
    )

    instruments = st.text_input(
        "使用する楽器",
        placeholder="例：エレキギター、ドラム、トランペット、鐘"
    )

    development = st.text_area(
        "曲の展開",
        placeholder="例：短い静かなイントロから始まり、サビで一気に激しくなる",
        height=90
    )

    st.markdown("#### 生成歌詞の貼り付け")
    lyrics = st.text_area(
        "ChatGPTで生成した歌詞",
        value=st.session_state["lyrics"],
        key="lyrics_input",
        height=260,
        placeholder="ChatGPTで作成した歌詞を、セクション見出しも含めて貼り付けてください"
    )
    st.session_state["lyrics"] = lyrics

    create_suno_prompt = st.button(
        "Suno専用楽曲生成プロンプトを作成",
        type="primary",
        key="create_suno_prompt"
    )

if create_suno_prompt:
    if not lyrics.strip():
        st.warning("先にChatGPTで生成した歌詞を貼り付けてください。")
    else:
        vocal_text = f"{vocal} vocal" if vocal != "指定なし" else "vocal style not specified"
        suno_prompt = f"""Genre: {genre}
Vocal: {vocal_text}
Musical style and atmosphere: {music_style if music_style.strip() else "Follow the mood of the lyrics"}
Instruments: {instruments if instruments.strip() else "Choose instruments suitable for the genre and lyrics"}
Song development: {development if development.strip() else "Build the arrangement naturally according to the lyrics"}

Reflect the story, character actions, scenes, and emotional progression in the lyrics.
Use rhythm, melody, harmony, dynamics, and instrumentation to express them.
Create a coherent song with clear section-to-section development."""
        st.session_state["suno_prompt"] = suno_prompt

if st.session_state["suno_prompt"]:
    st.subheader("作成されたSuno用Styleプロンプト")
    st.code(st.session_state["suno_prompt"], language="text")
    st.subheader("Suno用Lyrics")
    st.code(st.session_state["lyrics"], language="text")
    st.link_button("Sunoを開く", "https://suno.com/")
    st.caption("Style欄とLyrics欄をそれぞれコピーして、Sunoに貼り付けてください。")

# ==========================================
# 3. 生成した曲の特徴
# ==========================================

st.header("3. 生成した曲の特徴")

st.write(
    "Sunoで生成した楽曲ファイルを登録し、使用した歌詞とStyleプロンプト、"
    "生成結果について一画面で確認・記録できます。"
)

with st.container(border=True):
    audio_file = st.file_uploader(
        "生成した楽曲を入力（音声ファイル）",
        type=["mp3", "wav", "m4a", "ogg"]
    )

    if audio_file is not None:
        st.audio(audio_file)
        st.success(f"楽曲を読み込みました：{audio_file.name}")
    else:
        st.info("生成した音声ファイルをアップロードすると、ここで再生できます。")

    st.text_area(
        "生成楽曲についての特徴・評価メモ",
        placeholder="例：イントロのトランペットが弱かった。サビの盛り上がりは希望に近かった。",
        height=100,
        key="music_review"
    )

# 生成結果をまとめて確認
st.subheader("生成内容の確認")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### 歌詞")
    st.code(
        st.session_state["lyrics"] or "まだ歌詞が入力されていません。",
        language="text"
    )

with col2:
    st.markdown("#### Suno Styleプロンプト")
    st.code(
        st.session_state["suno_prompt"] or "まだSuno用プロンプトが作成されていません。",
        language="text"
    )

st.divider()
st.caption(
    "※このアプリはプロンプト作成と生成結果の確認を支援します。"
    "ChatGPTやSunoへの送信・楽曲生成は、各サービス上で手動で行います。"
)
