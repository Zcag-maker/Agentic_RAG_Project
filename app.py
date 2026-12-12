import streamlit as st
from rag import build_index, get_embeddings, retrieve

st.set_page_config(page_title='Agentic RAG Research Assistant', page_icon='🔎', layout='wide')
st.title('Agentic RAG Research Assistant')
st.caption('Local FAISS retrieval • Tavily web search • CrewAI multi-agent review')
@st.cache_resource
def embeddings():
    return get_embeddings()
@st.cache_resource
def index(extended, size, overlap):
    return build_index(extended, size, overlap, embeddings())
with st.sidebar:
    extended = st.checkbox('Include extended knowledge base', True)
    size = st.select_slider('Chunk size', [250,400,600,800], value=400)
    overlap = st.slider('Chunk overlap', 0, 100, 60)
    mode = st.radio('Mode', ['Local retrieval (no API keys)', 'Full agent research'])
    if st.button('Rebuild index'):
        index.clear()
question = st.text_area('Research question', 'How does RAG reduce hallucinations?')
if st.button('Run research', type='primary'):
    st.session_state.pop('result', None)
    try:
        with st.spinner('Building index and retrieving evidence...'):
            store, chunks = index(extended, size, overlap)
            hits = retrieve(store, question) if question.strip() else []
            if not hits:
                raise ValueError('Enter a non-empty question.')
            if mode == 'Full agent research':
                from agents import run_crew
                result = run_crew(question, store)
            else:
                result = {'evidence': {'local': hits, 'web': []}, 'report': None, 'stages': {}}
            st.session_state['result'] = result
    except Exception as exc:
        st.error(f'Research failed: {type(exc).__name__}. Check configuration and connectivity; see terminal logs.')
        # Avoid echoing provider exceptions that may contain sensitive details.
if 'result' in st.session_state:
    result = st.session_state['result']
    if result['report']:
        st.markdown(result['report'])
        st.download_button('Download Markdown report', result['report'], 'research_report.md', 'text/markdown')
    else:
        st.info('Retrieval only: the following are document excerpts, not an LLM-generated answer.')
    with st.expander('Local evidence', expanded=not bool(result['report'])):
        for item in result['evidence']['local']:
            st.write(item)
    with st.expander('Web evidence'):
        st.write(result['evidence']['web'])
    with st.expander('Agent outputs'):
        for role, output in result['stages'].items():
            st.subheader(role); st.markdown(output)
