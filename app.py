import os
import time
import streamlit as st

# =================================
# 1. WEBSITE SETTINGS
# =================================

st.set_page_config(
    page_title="For Giada ❤️",
    page_icon="💕",
    layout="centered",
)

# =================================
# 2. SESSION STATE & HELPERS
# =================================

if "page" not in st.session_state:
    st.session_state.page = 1


def go_to(page: int) -> None:
    st.session_state.page = page
    st.rerun()


def reveal_words(text: str, heading: str = "###", delay: float = 0.12) -> None:
    box = st.empty()
    words = text.split()
    for i in range(1, len(words) + 1):
        box.markdown(f"{heading} {' '.join(words[:i])}")
        time.sleep(delay)


# =================================
# 3. BACKGROUND MUSIC
# =================================

music_file = "assets/music.mp3"
if os.path.exists(music_file):
    st.audio(music_file, format="audio/mp3", loop=True)

# =================================
# 4. PAGE ONE: WELCOME
# =================================

if st.session_state.page == 1:
    st.title("Hey Giada ❤️")
    st.markdown("### I have a little question for you...")

    st.image(
        "https://images.unsplash.com/photo-1490730141103-6cac27aaab94?w=800",
        caption="A beautiful moment for us ❤️",
        use_container_width=True,
    )

    st.markdown("## Do you still love me? 💗")
    st.write("")

    if st.button("YES ❤️", use_container_width=True):
        st.session_state.show_balloons_p2 = True
        go_to(2)

# =================================
# 5. PAGE TWO: FLYING EXPERIENCE
# =================================

elif st.session_state.page == 2:
    if st.session_state.get("show_balloons_p2"):
        st.balloons()
        st.session_state.show_balloons_p2 = False

    with st.container(border=True):
        st.title("☁️ Welcome to our little sky ❤️")
        reveal_words("You make my world beautiful. Every moment with you feels magical.", heading="###")
        st.markdown("✨ 💗 ❤️ 💕 ✨")

    if st.button("Make it snow ❄️", use_container_width=True):
        st.snow()

    st.subheader("Our journey is just beginning...")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Continue 💕", use_container_width=True):
            go_to(3)
    with col2:
        if st.button("Go Back", use_container_width=True):
            go_to(1)

# =================================
# 6. PAGE THREE: OUR STORY
# =================================

elif st.session_state.page == 3:
    st.title("Our Little Story ❤️")
    st.subheader("The best part of my life is having you in it.")
    st.write("Every memory we make together means something special to me.")

    st.markdown("### Add our pictures 📸")
    photos = st.file_uploader(
        "Upload pictures of you and Giada",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True,
    )

    if photos:
        for photo in photos:
            st.image(
                photo,
                caption="A special memory ❤️",
                use_container_width=True,
            )

    st.write("")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Continue to the big question 💍", use_container_width=True):
            go_to(4)
    with col2:
        if st.button("Go Back", use_container_width=True):
            go_to(2)

# =================================
# 7. PAGE FOUR: THE BIG QUESTION
# =================================

elif st.session_state.page == 4:
    st.title("Giada... ❤️")
    st.markdown("## Will you marry me someday? 💍")
    st.write(
        "I know we have a whole future ahead of us, "
        "but I hope I get to keep making memories with you."
    )

    col1, col2 = st.columns(2)
    with col1:
        if st.button("YES ❤️", use_container_width=True):
            st.session_state.answer = True
            st.session_state.show_balloons_p4 = True
            st.rerun()

    with col2:
        if st.button("I need to think 💗", use_container_width=True):
            st.session_state.answer = False
            st.rerun()

    if st.session_state.get("answer") is True:
        if st.session_state.get("show_balloons_p4"):
            st.balloons()
            st.session_state.show_balloons_p4 = False

        st.success("A beautiful future starts with beautiful memories! ❤️")

        with st.container(border=True):
            st.markdown("## A letter for you 💌")
            st.write("Giada,")
            st.write("I just want you to know how special you are to me.")
            st.write("Thank you for being part of my life.")
            st.write("I hope we continue growing together, laughing together and creating memories.")
            st.write("I love you. ❤️")

    elif st.session_state.get("answer") is False:
        st.info("That's okay. Take your time. ❤️")

    st.write("")
    if st.button("Start our story again 🔄", use_container_width=True):
        st.session_state.answer = None
        go_to(1)