import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
from io import BytesIO

st.set_page_config(page_title='AI Language Translator', page_icon='🌐', layout='wide')
st.title('🌐 AI Language Translation Tool')
st.subheader('CodeAlpha - Artificial Intelligence Internship')
st.write('Translate text from one language to another.')
st.divider()
languages = {'English':'en','Hindi':'hi','Punjabi':'pa','Urdu':'ur','French':'fr','Spanish':'es','German':'de','Italian':'it','Japanese':'ja','Chinese (Simplified)':'zh-CN','Arabic':'ar','Russian':'ru','Bengali':'bn','Tamil':'ta','Telugu':'te','Korean':'ko','Portuguese':'pt','Gujarati':'gu','Marathi':'mr'}
for key, value in {'result':'','audio':None,'result_lang':'hi'}.items():
    if key not in st.session_state:
        st.session_state[key] = value
col1, col2 = st.columns(2)
with col1:
    source = st.selectbox('Select Source Language', ['Auto Detect'] + list(languages), index=1)
    input_text = st.text_area('Enter Text', height=200, max_chars=4500, placeholder='Type your text here...')
with col2:
    target = st.selectbox('Select Target Language', list(languages), index=1)
if st.button('Translate Text', type='primary', use_container_width=True):
    st.session_state.result = ''
    st.session_state.audio = None
    if not input_text.strip():
        st.warning('Please enter some text.')
    else:
        source_code = 'auto' if source == 'Auto Detect' else languages[source]
        target_code = languages[target]
        try:
            with st.spinner('Translating...'):
                translated_text = input_text if source_code == target_code else GoogleTranslator(source=source_code, target=target_code).translate(input_text)
                if not translated_text:
                    raise ValueError('No translation received.')
                st.session_state.result = translated_text
                st.session_state.result_lang = target_code
            st.success('Translation completed successfully!')
        except Exception as e:
            st.error(f'Translation failed: {e}')
with col2:
    st.write('Translated Text')
    if st.session_state.result:
        st.code(st.session_state.result, language=None, wrap_lines=True)
    else:
        st.info('Your translation will appear here.')
if st.session_state.result:
    st.divider()
    download_col, audio_col = st.columns(2)
    with download_col:
        st.download_button('Download Translation', data=st.session_state.result, file_name='translation.txt', mime='text/plain', use_container_width=True)
    with audio_col:
        if st.button('Listen to Translation', use_container_width=True):
            try:
                with st.spinner('Generating audio...'):
                    audio_file = BytesIO()
                    gTTS(text=st.session_state.result, lang=st.session_state.result_lang).write_to_fp(audio_file)
                    st.session_state.audio = audio_file.getvalue()
            except Exception:
                st.warning('Audio is unavailable for this language or the service could not be reached.')
    if st.session_state.audio:
        st.audio(st.session_state.audio, format='audio/mp3')
st.divider()
st.caption('Developed for CodeAlpha AI Internship | Python, Streamlit and deep-translator')
